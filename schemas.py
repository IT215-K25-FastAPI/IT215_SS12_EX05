from pydantic import BaseModel
from typing import Optional
from datetime import datetime


class DiscountResponse(BaseModel):
    id: int
    code: str
    description: Optional[str] = None
    discount_percent: float
    is_active: bool
    is_deleted: bool
    deleted_at: Optional[datetime] = None
    created_at: datetime

    model_config = {"from_attributes": True}
