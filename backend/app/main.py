from fastapi import FastAPI, Depends, HTTPException,status
from sqlalchemy.orm import Session
from fastapi.responses import JSONResponse
from . import schemas, crud, dependencies, models

app = FastAPI()


# --- Helper to handle exceptions ---
def handle_exception(e):
    return JSONResponse(status_code=500, content={"detail": str(e)})


# --- Register Buyer ---
@app.post("/register/buyer")
def register_buyer(buyer: schemas.BuyerRegister, db: Session = Depends(dependencies.get_db)):
    try:
        new_buyer = crud.create_buyer(db, buyer)
        return {"message": "Buyer registered", "buyer_id": new_buyer.user_id}
    except Exception as e:
        return handle_exception(e)


# --- Register Seller ---
@app.post("/register/seller")
def register_seller(seller: schemas.SellerRegister, db: Session = Depends(dependencies.get_db)):
    try:
        new_seller = crud.create_seller(db, seller)
        return {"message": "Seller registered", "seller_id": new_seller.seller_id}
    except Exception as e:
        return handle_exception(e)


# --- Login ---
@app.post("/login")
def login(data: schemas.LoginRequest, db: Session = Depends(dependencies.get_db)):
    try:
        user, user_type = crud.authenticate_user(db, data.username, data.password)
        if not user:
            raise HTTPException(status_code=401, detail="Invalid credentials")
        return {"message": f"Login successful as {user_type}",
                "id": user.user_id if user_type == "buyer" else user.seller_id,
                "username": user.username}
    except HTTPException as he:
        raise he
    except Exception as e:
        return handle_exception(e)


# --- Get AI Agents ---
@app.get("/agents")
def get_agents(db: Session = Depends(dependencies.get_db)):
    try:
        agents = db.query(models.AIAgent).all()
        return [
            {
                "agent_id": a.agent_id,
                "seller_id": a.seller_id,
                "title": a.title,
                "description": a.description,
                "category": a.category,
                "price": float(a.price),
                "currency": a.currency,
                "thumbnail_url": a.thumbnail_url,
                "documentation_url": a.documentation_url
            }
            for a in agents
        ]
    except Exception as e:
        return handle_exception(e)
    
get_db = dependencies.get_db
@app.get("/ai_agents/", response_model=list[schemas.AiAgentOut])
def read_ai_agents(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    agents = crud.get_ai_agents(db, skip=skip, limit=limit)
    return agents

# ----------------
# Seller: Upload new AI agent
# ----------------
@app.post("/upload_agent/", response_model=schemas.AiAgentOut, status_code=status.HTTP_201_CREATED)
def upload_agent(agent: schemas.AiAgentCreate, db: Session = Depends(get_db)):
    # basic seller check could go here (exists and verified)
    # e.g., if not db.query(models.Seller).get(agent.seller_id): raise HTTPException...
    created = crud.create_ai_agent(db, agent)
    return created

# ----------------
# Buyer: Create order
# ----------------
@app.post("/order", response_model=schemas.OrderOut, status_code=status.HTTP_201_CREATED)
def create_order(order: schemas.OrderCreate, db: Session = Depends(get_db)):
    # Basic validation: ensure agent exists and price is valid
    agent = crud.get_ai_agent_by_id(db, order.agent_id)
    if not agent:
        raise HTTPException(status_code=404, detail="Agent not found")

    # you might want to verify buyer and seller exist as well
    # Optionally validate price == agent.price (or allow override for discounts)
    order_db = crud.create_order(db, order)
    return order_db

# @app.get("/earning_sum")
# def get_earning_sum(seller_id: int, db: Session = Depends(get_db)):
#     try:
#         total_earnings = db.query(models.Order).filter(models.Order.seller_id == seller_id, models.Order.status == 'completed').with_entities(func.sum(models.Order.price)).scalar() or 0
#         return {"seller_id": seller_id, "total_earnings": float(total_earnings)}
#     except Exception as e:
#         return handle_exception(e)

