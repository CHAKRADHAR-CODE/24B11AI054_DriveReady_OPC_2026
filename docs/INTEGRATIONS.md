# Channel and Provider Integrations

## Telegram
Create a bot with BotFather, store its token in a secret manager, configure a webhook URL over HTTPS, validate incoming updates, and pass messages to the RentVerse assistant. Never commit the token.

## Instagram
Use Meta's supported Instagram Messaging API for an eligible professional account. Configure the Meta app, required permissions, webhook subscription, access token and app review as applicable. Instagram messaging availability and rules depend on Meta account/app eligibility.

## Website
Build a responsive frontend that calls the FastAPI endpoints. Authenticate owner/admin actions. Do not expose MongoDB or provider secrets in browser code.

## Owner email
Set SMTP host, port, username/password and sender address in the deployment environment. Use TLS and verify delivery. The current adapter sends a minimal booking-request email only when configured.

## Online payment
Select a supported payment gateway for the business and country. Create payment orders server-side, store provider order IDs, verify webhook signatures, make webhook handling idempotent, and only then update payment status. Do not collect card credentials in RentVerse chat.

## Production checklist
- HTTPS and secure webhook validation.
- Authentication and role-based owner access.
- Input validation, rate limits, audit logs and backups.
- Privacy policy, terms, cancellation/refund rules and data-retention plan.
- Payment webhook verification and reconciliation.
- Monitoring, error reporting and end-to-end tests.
