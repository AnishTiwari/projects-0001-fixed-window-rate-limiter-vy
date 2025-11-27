from fastapi import APIRouter
from app.email.models import SenderDetails
from app.email.email_service import FixedWindowEmailService
from pydantic import BaseModel

router = APIRouter()
email_service = FixedWindowEmailService()


class EmailRequest(BaseModel):
    sender_email: str
    email_count: int
    ip_address: str


@router.post("/email")
def post_email(request_data: EmailRequest):
    sender_details = SenderDetails(
        ip_address=request_data.ip_address,
        sender_email=request_data.sender_email
    )
    email_service.send_email(sender_details, request_data.email_count)
    return {"status": "ok"}
