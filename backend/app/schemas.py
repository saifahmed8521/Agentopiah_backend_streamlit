from pydantic import BaseModel, HttpUrl
from typing import Optional
from datetime import datetime


class BuyerRegister(BaseModel):
    username: str
    name: str
    email: str
    password: str

class SellerRegister(BaseModel):
    username: str
    name: str
    email: str
    password: str

class LoginRequest(BaseModel):
    username: str
    password: str


class AiAgentBase(BaseModel):
    seller_id: int
    title: str
    description: Optional[str] = None
    category: Optional[str] = None
    version: Optional[str] = None
    price: Optional[float] = 0.0
    currency: Optional[str] = "INR"
    download_link: Optional[str] = None
    thumbnail_url: Optional[str] = None
    demo_image: Optional[str] = None
    demo_video_url: Optional[str] = None
    documentation_url: Optional[str] = None
    status: Optional[str] = "active"

class AiAgentCreate(AiAgentBase):
    seller_id: int
    title: str
    description: Optional[str] = None
    category: Optional[str] = None
    version: Optional[str] = None
    price: Optional[float] = 0.0
    currency: Optional[str] = "INR"
    download_link: Optional[str] = None
    thumbnail_url: Optional[str] = None
    demo_image: Optional[str] = None
    demo_video_url: Optional[str] = None
    documentation_url: Optional[str] = None
    status: Optional[str] = "active"

class AiAgentOut(AiAgentBase):
    agent_id: int
    created_at: Optional[datetime]
    updated_at: Optional[datetime]

    class Config:
        orm_mode = True

# -------------------
# Order schemas
# -------------------
class OrderBase(BaseModel):
    buyer_id: int
    seller_id: int
    agent_id: int
    price: float
    currency: Optional[str] = "INR"
    status: Optional[str] = "pending"
    payment_method: Optional[str] = "upi"
    transaction_id: Optional[str] = None

class OrderCreate(OrderBase):
    buyer_id: int
    seller_id: int
    agent_id: int
    price: float
    currency: Optional[str] = "INR"
    status: Optional[str] = "pending"
    payment_method: Optional[str] = "upi"
    transaction_id: Optional[str] = None

class OrderOut(OrderBase):
    order_id: int
    created_at: Optional[datetime]
    updated_at: Optional[datetime]
    completed_at: Optional[datetime]

    class Config:
        orm_mode = True

