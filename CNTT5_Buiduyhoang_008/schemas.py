from pydantic import BaseModel
from typing import Any, Optional

class OrderCreate(BaseModel):
    customer_name: str
    product_code: str
    total_amount: float
    status: str

    class Config:
        from_attributes = True

class OrderResponse(BaseModel):
    id: int
    customer_name: str
    product_code: str
    total_amount: float
    status: str

    class Config:
        from_attributes = True

class UnifiedResponse(BaseModel):
    statusCode: int
    error: Optional[str] = None
    message: str
    data: Optional[Any] = None