# Day 9 — RentVerse End-to-End Testing, Deployment, and Final Review

## Objective
Bring all nine learning days together and prepare a safe demo of the multi-category rental platform.

## End-to-end customer journey
1. Customer opens Telegram, Instagram, or website chat.
2. Assistant identifies the language and rental intent.
3. It searches the shared MongoDB catalogue for bikes, cars, scooters, commercial vehicles, or other items.
4. It checks availability for the exact pickup/return period and quantity.
5. It calculates a quote using the stored owner rate and shows the full booking summary.
6. Customer explicitly confirms the summary.
7. Booking service rechecks stock and immediately stores the booking as `CONFIRMED`.
8. Customer selects online or offline payment. Payment stays `UNPAID` until verified or collected.
9. Owner receives a booking notification email after the booking is stored.
10. Customer receives the booking reference and status in the same channel.

## Final test checklist
- Search every rental category and multiple cities.
- Test Telugu, English, and Hindi messages.
- Test missing dates, invalid periods, zero quantity, and over-budget filters.
- Test overlapping bookings and unavailable inventory.
- Verify consent is required and confirmation is immediate after a successful stock recheck.
- Verify online and offline payment states; never mark paid without verification.
- Verify owner notification and channel reply behavior.
- Verify invalid webhook signatures and unauthenticated booking lookups are rejected.
- Verify policy answers cite owner-approved documents.

## Deployment order
1. Configure MongoDB and seed owner-approved inventory.
2. Configure model and email secrets in the hosting provider's environment settings.
3. Deploy the secured backend with HTTPS.
4. Configure Telegram webhook, Meta/Instagram webhook, and website widget endpoint.
5. Configure payment provider and signed webhook handling before enabling online payments.
6. Run end-to-end tests in a sandbox before public launch.

**Production blockers:** the learning code needs atomic inventory reservations/transactions, authentication and authorization, rate limiting, webhook signature verification, payment provider integration, privacy/retention rules, logging, backups, and monitoring. Do not accept real public bookings until these are implemented and tested.

## Demo acceptance criteria
A demo is successful when the assistant uses one shared catalogue, never invents availability or prices, requires customer consent, confirms an available booking immediately, keeps payment state accurate, and returns the same booking reference through the originating channel.
