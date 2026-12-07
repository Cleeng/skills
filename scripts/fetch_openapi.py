#!/usr/bin/env python3
"""Rebuild the MediaStore API and Core API 3.1 OpenAPI files from developers.cleeng.com.

Reads the page list from https://developers.cleeng.com/llms.txt, so only pages published
in the API reference are included. Each reference page carries a one-operation OpenAPI
definition; this script merges them into one file per API and writes an endpoint index.

Usage: python3 scripts/fetch_openapi.py
Prints a JSON summary on stdout. Standard library only.
"""

import json
import re
import sys
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "skills" / "cleeng-integration-review" / "references" / "openapi"
SITE = "https://developers.cleeng.com"
APIS = [
    ("MediaStore API", "mediastore-api.json"),
    ("API 3.1", "core-api-3.1.json"),
]
METHODS = ("get", "put", "post", "patch", "delete", "head", "options")
LINK_RE = re.compile(r"^\s*- \[(?P<title>.+?)\]\((?P<url>https://developers\.cleeng\.com/reference/[^)]+\.md)\)", re.M)
SPEC_RE = re.compile(r"^# OpenAPI definition\s*\n+```json\n(.*?)\n```", re.S | re.M)


def fetch(url: str) -> str:
    request = urllib.request.Request(url, headers={"User-Agent": "cleeng-skills-openapi-sync"})
    with urllib.request.urlopen(request, timeout=30) as response:
        return response.read().decode("utf-8")


def section(llms: str, title: str) -> str:
    match = re.search(rf"^## API Reference: {re.escape(title)}\n(.*?)(?=^## |\Z)", llms, re.S | re.M)
    if not match:
        sys.exit(f"llms.txt has no section '## API Reference: {title}'")
    return match.group(1)


def strip_readme(node):
    if isinstance(node, dict):
        return {k: strip_readme(v) for k, v in node.items() if not k.startswith("x-readme")}
    if isinstance(node, list):
        return [strip_readme(v) for v in node]
    return node


def build(llms: str, title: str) -> tuple[dict, list[dict], list[str], list[str]]:
    merged: dict = {}
    endpoints: list[dict] = []
    warnings: list[str] = []
    skipped: list[str] = []
    for link in LINK_RE.finditer(section(llms, title)):
        url = link.group("url")
        page = fetch(url)
        found = SPEC_RE.search(page)
        if not found:
            skipped.append(url)  # guide pages have no operation
            continue
        spec = strip_readme(json.loads(found.group(1)))
        if not merged:
            merged = {k: spec[k] for k in ("openapi", "info", "servers", "security") if k in spec}
            merged["info"] = {"title": title, "version": spec.get("info", {}).get("version", "")}
            merged["paths"] = {}
            merged["components"] = {}
        for kind, items in spec.get("components", {}).items():
            target = merged["components"].setdefault(kind, {})
            for name, value in items.items():
                if name in target and target[name] != value:
                    warnings.append(f"{title}: components.{kind}.{name} differs between pages; kept the first")
                target.setdefault(name, value)
        doc_url = url.removesuffix(".md")
        for path, item in spec.get("paths", {}).items():
            target = merged["paths"].setdefault(path, {})
            for method, operation in item.items():
                if method not in METHODS:
                    warnings.append(f"{title}: {path} has path-level key '{method}'; dropped")
                    continue
                if method in target:
                    warnings.append(f"{title}: {method.upper()} {path} is on more than one page; kept the first")
                    continue
                target[method] = operation
                endpoints.append({
                    "method": method.upper(),
                    "path": path,
                    "summary": link.group("title").strip(),
                    "deprecated": bool(operation.get("deprecated")) or "[Deprecated]" in link.group("title"),
                    "doc": doc_url,
                })
    return merged, endpoints, warnings, skipped


def operation_lines(text: str) -> dict[tuple[str, str], tuple[int, int]]:
    """Map (path, method) to the 1-based first and last line of the operation in `text`."""
    ranges, in_paths, path, start, method = {}, False, None, 0, None
    for number, line in enumerate(text.splitlines(), 1):
        if line.startswith("  \"") and line.endswith(": {"):
            in_paths, path = line == '  "paths": {', None
        elif in_paths and line.startswith("    \"") and line.endswith(": {"):
            path = json.loads(line.strip()[:-3])
        elif path and line.startswith("      \"") and line.endswith(": {"):
            method, start = json.loads(line.strip()[:-3]), number
        elif method and line.rstrip(",") == "      }":
            ranges[(path, method.upper())] = (start, number)
            method = None
    return ranges


def index_md(results: list[tuple[str, str, dict, list[dict], dict]]) -> str:
    lines = [
        "# Published MediaStore API and Core API 3.1 endpoints",
        "",
        "Generated by `python3 scripts/fetch_openapi.py` from developers.cleeng.com.",
        "Lists only the endpoints published in the API reference. Do not edit by hand.",
        "",
        "To read one operation, open the definition file at the line range in the Lines column.",
        "",
    ]
    for title, filename, spec, endpoints, ranges in results:
        servers = ", ".join(f"`{s['url']}`" for s in spec.get("servers", []))
        lines += [
            f"## {title}",
            "",
            f"Definition: `references/openapi/{filename}`. Server in the published definition: {servers}.",
            "",
            "| Method | Path | Summary | Lines | Docs |",
            "|---|---|---|---|---|",
        ]
        for e in endpoints:
            summary = e["summary"].replace("|", "\\|")
            if e["deprecated"] and "deprecated" not in summary.lower():
                summary += " (deprecated)"
            first, last = ranges[(e["path"], e["method"])]
            lines.append(f"| {e['method']} | `{e['path']}` | {summary} | {first}-{last} | {e['doc']} |")
        lines.append("")
    return "\n".join(lines)


def main() -> None:
    llms = fetch(f"{SITE}/llms.txt")
    results, files, summary, warnings = [], {}, {}, []
    for title, filename in APIS:
        spec, endpoints, problems, skipped = build(llms, title)
        if not endpoints:
            sys.exit(f"No operations found for {title}; llms.txt or page format changed")
        text = json.dumps(spec, indent=2, ensure_ascii=False) + "\n"
        files[filename] = text
        results.append((title, filename, spec, endpoints, operation_lines(text)))
        summary[title] = {"file": f"{OUT.relative_to(ROOT)}/{filename}", "operations": len(endpoints), "pages_without_definition": skipped}
        warnings += problems
    files["endpoints.md"] = index_md(results)
    OUT.mkdir(parents=True, exist_ok=True)
    for filename, text in files.items():
        (OUT / filename).write_text(text, encoding="utf-8")
    for warning in warnings:
        print(warning, file=sys.stderr)
    print(json.dumps({"apis": summary, "warnings": len(warnings)}, indent=2))


if __name__ == "__main__":
    main()
