"""Optional owner email notifications using configured SMTP."""
import smtplib
from email.message import EmailMessage
from app.config import get_settings

def notify_owner_new_request(booking: dict) -> bool:
    settings = get_settings()
    if not all([settings.owner_email, settings.smtp_host, settings.smtp_from_email]):
        return False
    message = EmailMessage()
    message["Subject"] = f"New RentVerse booking {booking['booking_id']}"
    message["From"] = settings.smtp_from_email
    message["To"] = settings.owner_email
    message.set_content(
        "A new booking has been confirmed after an availability check.\n\n"
        f"Booking ID: {booking['booking_id']}\n"
        f"Item ID: {booking['item_id']}\n"
        f"Customer: {booking['customer_name']}\n"
        f"Pickup: {booking['pickup_at']}\n"
        f"Return: {booking['return_at']}\n"
        f"Quantity: {booking['quantity']}\n"
        f"Payment status: {booking['payment_status']}\n"
    )
    try:
        with smtplib.SMTP(settings.smtp_host, settings.smtp_port, timeout=15) as smtp:
            smtp.starttls()
            if settings.smtp_username and settings.smtp_password:
                smtp.login(settings.smtp_username, settings.smtp_password)
            smtp.send_message(message)
        return True
    except (OSError, smtplib.SMTPException):
        return False
