from abc import ABC, abstractmethod
from .models import SenderDetails


class EmailServiceInterface(ABC):
    @abstractmethod
    def send_email(self, sender_details: SenderDetails, email_count: int):
        pass
