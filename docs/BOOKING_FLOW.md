# RentVerse Booking Flow

1. Customer chooses category/item, city, pickup and return date/time, quantity and language.
2. API searches active catalogue entries.
3. API checks quantity remaining across overlapping pending and confirmed bookings.
4. API calculates an indicative quote using the configured daily rate.
5. Customer reviews details and explicitly consents to save a request.
6. API creates a booking with status `PENDING_OWNER` and payment status `UNPAID`.
7. Owner reviews and approves or declines. Approval must recheck availability to prevent race conditions.
8. If online payment is selected, create a payment session with a supported provider. Verify signed webhook events server-side before setting `PAID`.
9. Only after the required owner approval and payment rules are satisfied should booking status become `CONFIRMED`.
10. Notify customer and owner through configured adapters.

## Status values

- Booking: `PENDING_OWNER`, `CONFIRMED`, `DECLINED`, `CANCELLED`, `COMPLETED`.
- Payment: `UNPAID`, `PENDING`, `PAID`, `FAILED`, `REFUNDED`.

Never treat a chat message, browser redirect, or client-side success screen as proof of payment.
