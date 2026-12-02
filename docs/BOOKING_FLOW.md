# RentVerse Booking Flow

1. Customer selects category/item, city, pickup and return date/time, quantity and language.
2. Search active catalogue entries.
3. Check available quantity against overlapping confirmed bookings.
4. Calculate an indicative quote from the owner-entered daily rate.
5. Show the complete details and obtain explicit customer consent.
6. If enough quantity is available, create a `CONFIRMED` booking immediately.
7. Keep payment status `UNPAID` until cash/offline collection is recorded or a verified online gateway callback confirms payment.
8. Notify the owner by email if SMTP is configured.
9. Notify the customer through the originating channel once its adapter is configured.

## Status values
- Booking: `CONFIRMED`, `CANCELLED`, `COMPLETED`.
- Payment: `UNPAID`, `PENDING`, `PAID`, `FAILED`, `REFUNDED`.

## Production safeguards
The starter API's check-then-insert sequence is not atomic under concurrent requests. Before production, use a MongoDB transaction or atomic inventory-hold mechanism, add idempotency keys, and test race conditions. Verify payment webhook signatures server-side; never trust a client redirect or chat message as proof of payment.
