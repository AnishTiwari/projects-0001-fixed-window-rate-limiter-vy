from pydantic import BaseModel


class SenderDetails(BaseModel):
    ip_address: str
    sender_email: str
