from pydantic import BaseModel, Field


class NotificationMessage(BaseModel):
    recipient_email: str = Field(..., min_length=5, max_length=254)
    template_name: str = Field(..., min_length=2, max_length=64)
    context: dict[str, str] = Field(default_factory=dict)


class DispatchResult(BaseModel):
    sent: bool
    recipient_email: str
    subject: str
