from db.postgresql import get_postgres_connection, get_postgres_cursor
from .models import SenderDetails
from .interface import EmailServiceInterface
from .strategies import FixedWindowStrategy
import time


class EmailService(EmailServiceInterface):
    def send_email(self, sender_details: SenderDetails, email_count: int):
        """
        Send multiple emails and save to database
        """
        for i in range(email_count):
            self._save_one_email(
                from_email=sender_details.sender_email,
                to_email="recipient@example.com",
                subject=f"Email #{i+1} from {sender_details.sender_email}",
                email=f"This is email number {i+1} of {email_count}"
            )

    def _save_one_email(self, from_email: str, to_email: str, subject: str, email: str):
        """
        Save an email to the database and return the ID of the inserted record.
        """
        time.sleep(0.2)
        connection = get_postgres_connection()
        if not connection:
            raise Exception("Failed to connect to database")    
        try:
            cursor = get_postgres_cursor(connection)
            cursor.execute(
                """
                INSERT INTO emails (from_email, to_email, subject, email)
                VALUES (%s, %s, %s, %s)
                """,
                (from_email, to_email, subject, email)
            )
            connection.commit()
        finally:
            connection.close()


class FixedWindowEmailService(EmailService):
    def __init__(self, max_emails_per_ip: int = 10, max_emails_per_sender: int = 5):
        self.ip_strategy = FixedWindowStrategy(max_emails_per_ip, 3600)
        self.email_strategy = FixedWindowStrategy(max_emails_per_sender, 900)
    
    def send_email(self, sender_details: SenderDetails, email_count: int):
        ip_key = f"ip_limit:{sender_details.ip_address}"
        email_key = f"email_limit:{sender_details.sender_email}"
        
        ip_allowed, ip_pending = self.ip_strategy.get_allowed_count(ip_key, email_count)
        email_allowed, email_pending = self.email_strategy.get_allowed_count(email_key, ip_allowed)

        final_allowed = email_allowed
        if final_allowed > 0:
            super().send_email(sender_details, final_allowed)