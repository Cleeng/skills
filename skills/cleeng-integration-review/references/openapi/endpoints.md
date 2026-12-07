# MediaStore API and Core API 3.1 endpoints

The endpoints in the developers.cleeng.com API reference for these two APIs. To read one operation, open the definition file at the line range in the Lines column.

## MediaStore API

Definition: `references/openapi/mediastore-api.json`. Server in the published definition: `https://mediastoreapi-sandbox.cleeng.com`.

| Method | Path | Summary | Lines | Docs |
|---|---|---|---|---|
| POST | `/customers` | Register | 19-269 | https://developers.cleeng.com/reference/register |
| POST | `/auths` | Login | 272-455 | https://developers.cleeng.com/reference/login |
| POST | `/auths/refresh_token` | Refresh token | 458-645 | https://developers.cleeng.com/reference/refresh-token |
| GET | `/publishers/{publisherId}/consents` | Fetch publisher consents | 648-789 | https://developers.cleeng.com/reference/fetch-publisher-consents |
| PUT | `/customers/{customerId}/consents` | Update customer's consents | 792-936 | https://developers.cleeng.com/reference/update-customers-consents |
| PATCH | `/customers/passwords` | Update password | 1098-1257 | https://developers.cleeng.com/reference/update-password |
| POST | `/orders` | Create order | 1260-1656 | https://developers.cleeng.com/reference/create-order |
| GET | `/campaigns` | List campaigns | 1659-1882 | https://developers.cleeng.com/reference/msd-list-campaigns |
| GET | `/entitlements/{offerId}` | Get entitlements | 1885-1982 | https://developers.cleeng.com/reference/get-entitlements |
| GET | `/offers` | Fetch offers | 1985-2169 | https://developers.cleeng.com/reference/fetch-offers |
| GET | `/offers/{offerId}` | Fetch offer details | 2172-2414 | https://developers.cleeng.com/reference/fetch-offer-details |
| GET | `/v2/offers/{offerId}` | [V2] Fetch offer details | 2417-2612 | https://developers.cleeng.com/reference/v2-fetch-offer-details |
| GET | `/gifts/{giftId}` | Get a gift | 2615-2783 | https://developers.cleeng.com/reference/get-a-gift |
| PATCH | `/gifts/{giftId}` | Update a gift | 2784-2989 | https://developers.cleeng.com/reference/update-a-gift |
| GET | `/gifts/verification/{code}` | Verify a gift | 2992-3101 | https://developers.cleeng.com/reference/verify-a-gift |
| POST | `/gifts/redeem/{code}` | Redeem a gift | 3104-3271 | https://developers.cleeng.com/reference/redeem-a-gift |
| POST | `/connectors/adyen/payment-methods` | Get Adyen payment methods | 3274-3386 | https://developers.cleeng.com/reference/get-adyen-payment-methods |
| POST | `/connectors/adyen/initial-payment` | Payment with Adyen | 3389-3980 | https://developers.cleeng.com/reference/adyen-initial-payment |
| POST | `/connectors/adyen/initial-payment/finalize` | Finalize payment with Adyen | 3983-4362 | https://developers.cleeng.com/reference/finalize-initial-payment |
| POST | `/connectors/paypal/v1/tokens` | Payment with PayPal Express Checkout | 4365-4511 | https://developers.cleeng.com/reference/payment-with-paypal-connector-v1 |
| POST | `/android/payment` | Android Payment [Deprecated] | 4514-4703 | https://developers.cleeng.com/reference/android-payment |
| POST | `/roku/payment` | Roku Payment | 4706-4878 | https://developers.cleeng.com/reference/roku-payment-ms |
| POST | `/payments` | Purchase without payment details | 4881-5064 | https://developers.cleeng.com/reference/payment-without-payment-details |
| GET | `/customers/{customerId}` | Fetch customer's data | 5067-5257 | https://developers.cleeng.com/reference/fetch-customers-data |
| PATCH | `/customers/{customerId}` | Update customer's data | 5258-5479 | https://developers.cleeng.com/reference/update-customers-data |
| GET | `/customers/{customerId}/subscriptions` | Fetch customer's subscriptions | 5482-5696 | https://developers.cleeng.com/reference/fetch-customers-subscriptions |
| GET | `/customers/{customerId}/passes` | Fetch customer's passes | 5699-5919 | https://developers.cleeng.com/reference/fetch-customers-passes |
| GET | `/customers/{customerId}/payment_details` | Fetch customer's payment details | 5922-5968 | https://developers.cleeng.com/reference/fetch-customers-payment-details |
| GET | `/customers/{customerId}/consents` | Fetch customer's consents | 937-1095 | https://developers.cleeng.com/reference/fetch-customers-consents |
| GET | `/customers/{customerId}/subscription_switches/{offerId}/availability` | Fetch available switches | 5971-6292 | https://developers.cleeng.com/reference/fetch-available-switches |
| PATCH | `/customers/{customerId}/subscriptions/{subscriptionId}` | Apply coupon | 6295-6452 | https://developers.cleeng.com/reference/apply-coupon |
| POST | `/connectors/adyen/payment-details` | Add Adyen payment details | 6455-6719 | https://developers.cleeng.com/reference/adyen-add-payment-details |
| POST | `/connectors/adyen/payment-details/finalize` | Finalize add Adyen payment details | 6722-6856 | https://developers.cleeng.com/reference/finalize-add-adyen-payment-details |
| DELETE | `/payment_details/{paymentDetailsId}` | Delete payment details | 6859-6979 | https://developers.cleeng.com/reference/delete-payment-details |
| POST | `/subscriptions/{subscriptionId}/pause` | Pause subscription | 6982-7370 | https://developers.cleeng.com/reference/ms-pause-subscription |
| POST | `/subscriptions/{subscriptionId}/resume` | Resume subscription | 7373-7649 | https://developers.cleeng.com/reference/ms-resume-subscription |
| POST | `/sso/auths` | SSO Login | 7652-7757 | https://developers.cleeng.com/reference/sso-login |

## API 3.1

Definition: `references/openapi/core-api-3.1.json`. Server in the published definition: `https://api.sandbox.cleeng.com/3.1/`.

| Method | Path | Summary | Lines | Docs |
|---|---|---|---|---|
| PUT | `/dunning_actions_settings/{dunning_actions_settings_type}` | Dunning actions | 19-148 | https://developers.cleeng.com/reference/dunning-actions |
| POST | `/orders` | Create an order | 151-562 | https://developers.cleeng.com/reference/create-an-order |
| GET | `/orders/{orderId}` | Get an order | 565-834 | https://developers.cleeng.com/reference/get-an-order |
| PATCH | `/orders/{orderId}` | Update an order | 835-1175 | https://developers.cleeng.com/reference/31-update-an-order |
| PATCH | `/payments/{paymentId}` | Update a payment | 1178-1429 | https://developers.cleeng.com/reference/update-a-payment |
| DELETE | `/payment_details/{paymentDetailsId}` | Delete payment details | 1432-1511 | https://developers.cleeng.com/reference/31-delete-payment-details |
| POST | `/customers` | Register customer | 1514-1774 | https://developers.cleeng.com/reference/register-customer |
| GET | `/customers` | List customers | 1775-1980 | https://developers.cleeng.com/reference/list-customers |
| PATCH | `/customers/{customerId}` | Update customer | 1983-2175 | https://developers.cleeng.com/reference/update-customer |
| POST | `/customers/request_password_reset` | Request password reset | 2289-2390 | https://developers.cleeng.com/reference/request-password-reset |
| DELETE | `/customers/{customerId}` | Delete customer | 2176-2286 | https://developers.cleeng.com/reference/delete-customer |
| POST | `/offers` | Create an offer | 2393-2997 | https://developers.cleeng.com/reference/create-an-offer |
| GET | `/offers` | List offers | 2998-3089 | https://developers.cleeng.com/reference/list-offers |
| GET | `/offers/{offerId}` | Get an offer | 3092-3365 | https://developers.cleeng.com/reference/get-an-offer |
| PATCH | `/offers/{offerId}` | Update an offer | 3366-3770 | https://developers.cleeng.com/reference/update-an-offer |
| POST | `/offers/{offerId}/activate` | Activate an offer | 3773-3951 | https://developers.cleeng.com/reference/activate-an-offer |
| POST | `/offers/{offerId}/deactivate` | Deactivate an offer | 3954-4132 | https://developers.cleeng.com/reference/deactivate-an-offer |
| POST | `/offers/{offerId}/localizations` | Create offer localization | 4135-4428 | https://developers.cleeng.com/reference/create-offer-localization |
| POST | `/offers/{offerId}/localizations/{countryCode}/activate` | Activate offer localization | 4431-4629 | https://developers.cleeng.com/reference/activate-offer-localization |
| POST | `/offers/{offerId}/localizations/{countryCode}/deactivate` | Deactivate offer localization | 4632-4815 | https://developers.cleeng.com/reference/deactivate-offer-localization |
| PATCH | `/offers/{offerId}/localizations/{countryCode}` | Update offer localization | 4818-5106 | https://developers.cleeng.com/reference/update-offer-localization |
| POST | `/offers/season-groups` | Create a season group | 5109-5180 | https://developers.cleeng.com/reference/create-a-season-group |
| PATCH | `/offers/season-groups/{id}` | Update a season group | 5231-5334 | https://developers.cleeng.com/reference/update-a-season-group |
| GET | `/offers/season-groups` | List season groups | 5181-5228 | https://developers.cleeng.com/reference/list-season-groups |
| GET | `/offers/season-groups/{id}` | Get a season group | 5335-5405 | https://developers.cleeng.com/reference/get-a-season-group |
| DELETE | `/offers/season-groups/{id}` | Delete a season group | 5406-5483 | https://developers.cleeng.com/reference/delete-a-season-group |
| POST | `/offers/season-groups/{id}/seasons` | Create a season in a season group | 5486-5594 | https://developers.cleeng.com/reference/create-a-season-in-a-season-group |
| PATCH | `/offers/season-groups/{id}/seasons/{seasonId}` | Update a season within a season group | 5597-5715 | https://developers.cleeng.com/reference/update-a-season-within-a-season-group |
| DELETE | `/offers/season-groups/{id}/seasons/{seasonId}` | Delete a season from a season group | 5716-5810 | https://developers.cleeng.com/reference/delete-a-season-from-a-season-group |
| POST | `/subscriptions` | Create subscription | 5813-6018 | https://developers.cleeng.com/reference/create-subscription |
| GET | `/subscriptions/{subscriptionId}` | Get a subscription | 6195-6465 | https://developers.cleeng.com/reference/get-a-subscription |
| GET | `/subscriptions` | List subscriptions | 6019-6192 | https://developers.cleeng.com/reference/list-subscriptions |
| PATCH | `/subscriptions/{subscriptionId}` | Update subscription | 6466-6699 | https://developers.cleeng.com/reference/update-subscription |
| POST | `/subscriptions/{subscriptionId}/activate` | Activate subscription | 6702-7012 | https://developers.cleeng.com/reference/activate-subscription |
| POST | `/subscriptions/{subscriptionId}/cancel` | Cancel subscription | 7015-7303 | https://developers.cleeng.com/reference/cancel-subscription |
| POST | `/subscriptions/{subscriptionId}/terminate` | Terminate subscription | 7306-7603 | https://developers.cleeng.com/reference/terminate-subscription |
| GET | `/subscription_switches/availability` | Fetch available switches | 7606-7993 | https://developers.cleeng.com/reference/31-fetch-available-switches |
| POST | `/subscription_switches` | Switch subscription | 7996-8219 | https://developers.cleeng.com/reference/31-switch-subscription |
| GET | `/subscription_switches` | List switches | 8220-8288 | https://developers.cleeng.com/reference/31-list-switches |
| GET | `/subscription_switches/{switchId}` | Fetch switch details | 8291-8363 | https://developers.cleeng.com/reference/31-fetch-switch-details |
| PATCH | `/subscription_switches/{switchId}` | Update switch | 8364-8508 | https://developers.cleeng.com/reference/31-update-switch |
| POST | `/subscriptions/{subscriptionId}/transfer` | Transfer subscription | 8511-8810 | https://developers.cleeng.com/reference/transfer-subscription |
| POST | `/subscriptions/{subscriptionId}/revive` | Revive subscription | 8813-9163 | https://developers.cleeng.com/reference/subscription-revive |
| POST | `/subscriptions/{subscriptionId}/renew` | Renew subscription | 9166-9500 | https://developers.cleeng.com/reference/renew-subscription |
| POST | `/subscriptions/{subscriptionId}/pause` | Pause subscription | 9503-9905 | https://developers.cleeng.com/reference/pause-subscription |
| POST | `/subscriptions/{subscriptionId}/resume` | Resume subscription | 9908-10246 | https://developers.cleeng.com/reference/resume-subscription |
| GET | `/gifts/{giftId}` | Get a gift | 10249-10358 | https://developers.cleeng.com/reference/31-get-a-gift |
| PATCH | `/gifts/{giftId}` | Update a gift | 10359-10569 | https://developers.cleeng.com/reference/31-update-a-gift |
| GET | `/gifts/{code}/verification` | Verify a gift | 10572-10753 | https://developers.cleeng.com/reference/31-verify-a-gift |
| POST | `/gifts/{code}/redeem` | Redeem a gift | 10756-10920 | https://developers.cleeng.com/reference/31-redeem-a-gift |
| POST | `/passes` | Create a pass | 10923-11120 | https://developers.cleeng.com/reference/create-pass |
| GET | `/passes/{passId}` | Get a pass | 11299-11441 | https://developers.cleeng.com/reference/get-pass |
| GET | `/passes` | List passes | 11121-11296 | https://developers.cleeng.com/reference/list-passes |
| PATCH | `/passes/{passId}` | Update a pass | 11442-11606 | https://developers.cleeng.com/reference/update-pass |
| POST | `/passes/{passId}/terminate` | Terminate a pass | 11609-11792 | https://developers.cleeng.com/reference/terminate-pass |
| POST | `/passes/{passId}/transfer` | Transfer a pass | 11795-12002 | https://developers.cleeng.com/reference/transfer-a-pass |
| GET | `/entitlements` | List entitlements | 12005-12161 | https://developers.cleeng.com/reference/list-entitlements |
| GET | `/entitlements/customer_id/{customerId}/offer_id/{offerId}` | Get entitlements | 12164-12260 | https://developers.cleeng.com/reference/get-entitlement |
| GET | `/campaigns` | List campaigns | 12263-12465 | https://developers.cleeng.com/reference/list-campaigns |
