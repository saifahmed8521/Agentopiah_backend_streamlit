from sqlalchemy import Column, Integer, String, TIMESTAMP, Text, DECIMAL
from .database import Base
import datetime

class BuyerInfo(Base):
    __tablename__ = "buyers_info"

    user_id = Column(Integer, primary_key=True, index=True)
    username = Column(String(50), unique=True, index=True, nullable=False)
    name = Column(String(100))
    email = Column(String(150), unique=True, index=True, nullable=False)
    password = Column(String(255), nullable=False)
    created_at = Column(TIMESTAMP, default=datetime.datetime.utcnow)
    updated_at = Column(TIMESTAMP, default=datetime.datetime.utcnow, onupdate=datetime.datetime.utcnow)


class SellerInfo(Base):
    __tablename__ = "sellers_info"

    seller_id = Column(Integer, primary_key=True, index=True)
    username = Column(String(50), unique=True, index=True, nullable=False)
    name = Column(String(100))
    email = Column(String(150), unique=True, index=True, nullable=False)
    password = Column(String(255), nullable=False)
    created_at = Column(TIMESTAMP, default=datetime.datetime.utcnow)
    updated_at = Column(TIMESTAMP, default=datetime.datetime.utcnow, onupdate=datetime.datetime.utcnow)

class AIAgent(Base):
    __tablename__ = "ai_agents"

    agent_id = Column(Integer, primary_key=True, index=True)
    seller_id = Column(Integer, nullable=False)
    title = Column(String(150), nullable=False)
    description = Column(Text)
    category = Column(String(50))
    price = Column(DECIMAL(10,2))
    currency = Column(String(10))
    download_link = Column(String(255))
    thumbnail_url = Column(String(255))
    demo_image = Column(String(255))
    demo_video_url = Column(String(255))
    status = Column(String(20), default="active")
    created_at = Column(TIMESTAMP, default=datetime.datetime.utcnow)
    updated_at = Column(TIMESTAMP, default=datetime.datetime.utcnow, onupdate=datetime.datetime.utcnow)
    documentation_url = Column(String(255))

class Order(Base):
    __tablename__ = "orders"

    order_id = agent_id = Column(Integer, primary_key=True, index=True)
    agent_id = Column(Integer , nullable=False)
    buyer_id = Column(Integer, nullable=False)
    seller_id = Column(Integer, nullable=False)
    price = Column(DECIMAL(10,2), nullable=False)
    currency = Column(String(10), default="INR")
    status = Column(String(20), default="pending")
    payment_method = Column(String(50), default="upi")
    transaction_id = Column(String(100), nullable=True)
    created_at = Column(TIMESTAMP, default=datetime.datetime.utcnow)
    updated_at = Column(TIMESTAMP, default=datetime.datetime.utcnow, onupdate=datetime.datetime.utcnow)
    completed_at = Column(TIMESTAMP, nullable=True)

# class 