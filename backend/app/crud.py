from sqlalchemy.orm import Session
from . import models, schemas, security
from datetime import datetime

def create_buyer(db: Session, buyer: schemas.BuyerRegister):
    hashed_pw = security.hash_password(buyer.password)
    db_buyer = models.BuyerInfo(
        username=buyer.username,
        name=buyer.name,
        email=buyer.email,
        password=hashed_pw
    )
    db.add(db_buyer)
    db.commit()
    db.refresh(db_buyer)
    return db_buyer

def create_seller(db: Session, seller: schemas.SellerRegister):
    hashed_pw = security.hash_password(seller.password)
    db_seller = models.SellerInfo(
        username=seller.username,
        name=seller.name,
        email=seller.email,
        password=hashed_pw
    )
    db.add(db_seller)
    db.commit()
    db.refresh(db_seller)
    return db_seller

def authenticate_user(db: Session, username: str, password: str):
    # Check Buyer first
    user = db.query(models.BuyerInfo).filter(models.BuyerInfo.username == username).first()
    user_type = "buyer"
    if not user:
        user = db.query(models.SellerInfo).filter(models.SellerInfo.username == username).first()
        user_type = "seller"

    if not user:
        return None, None

    if not security.verify_password(password, user.password):
        return None, None

    return user, user_type


def create_ai_agent(db: Session, agent_in: schemas.AiAgentCreate):
    agent = models.AIAgent(
        seller_id=agent_in.seller_id,
        title=agent_in.title,
        description=agent_in.description,
        category=agent_in.category,
        price=agent_in.price,
        currency=agent_in.currency,
        download_link=str(agent_in.download_link) if agent_in.download_link else None,
        thumbnail_url=str(agent_in.thumbnail_url) if agent_in.thumbnail_url else None,
        demo_image=str(agent_in.demo_image) if agent_in.demo_image else None,
        demo_video_url=str(agent_in.demo_video_url) if agent_in.demo_video_url else None,
        documentation_url=str(agent_in.documentation_url) if agent_in.documentation_url else None,
        status=agent_in.status,
        created_at=datetime.utcnow(),
        updated_at=datetime.utcnow()
    )
    db.add(agent)
    db.commit()
    db.refresh(agent)
    return agent

def get_ai_agents(db: Session, skip: int = 0, limit: int = 100):
    return db.query(models.AIAgent).filter(models.AIAgent.status != 'is_deleted' ).offset(skip).limit(limit).all()

def get_ai_agent_by_id(db: Session, agent_id: int):
    return db.query(models.AIAgent).filter(models.AIAgent.agent_id == agent_id).first()

# ---- Orders ----
def create_order(db: Session, order_in: schemas.OrderCreate):
    # Optionally, could verify buyer/seller existence and agent existence here
    order = models.Order(
        buyer_id=order_in.buyer_id,
        seller_id=order_in.seller_id,
        agent_id=order_in.agent_id,
        price=order_in.price,
        currency=order_in.currency,
        status=order_in.status,
        payment_method=order_in.payment_method,
        transaction_id=order_in.transaction_id,
        created_at=datetime.utcnow(),
        updated_at=datetime.utcnow()
    )
    db.add(order)
    db.commit()
    db.refresh(order)
    return order
