from datetime import datetime, timezone
from enum import Enum
from typing import Optional

from pydantic import BaseModel, EmailStr, Field


class Priority(str, Enum):
    low = "low"
    normal = "normal"
    high = "high"


class Category(str, Enum):
    billing = "billing"
    access = "access"
    product = "product"
    other = "other"


class RequestIn(BaseModel):
    customer_name: str = Field(min_length=2, max_length=120)
    email: EmailStr
    category: Category
    subject: str = Field(min_length=5, max_length=160)
    details: str = Field(min_length=10, max_length=4000)
    priority: Priority = Priority.normal
    reference_id: Optional[str] = Field(default=None, max_length=64)


class StructuredPayload(BaseModel):
    version: str = "REQUEST_PAYLOAD_V1"
    submitted_at: datetime
    customer_name: str
    email: EmailStr
    category: Category
    subject: str
    details: str
    priority: Priority
    reference_id: Optional[str] = None
    triage_queue: str
    sla_hours: int


class RequestOut(BaseModel):
    status: str
    case_id: str
    payload_version: str
    triage_queue: str
    sla_hours: int
    created_at: datetime


def build_payload(data: RequestIn) -> StructuredPayload:
    return StructuredPayload(
        submitted_at=datetime.now(timezone.utc),
        customer_name=data.customer_name.strip(),
        email=data.email,
        category=data.category,
        subject=data.subject.strip(),
        details=data.details.strip(),
        priority=data.priority,
        reference_id=data.reference_id,
        triage_queue="pending",
        sla_hours=24,
    )
