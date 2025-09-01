from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List

from . import models, schemas
from .database import engine, get_db

# Create all database tables
models.Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Wallet API",
    description="A simple API for managing user wallets and transactions.",
    version="1.0.0",
)

# Root endpoint (optional)
@app.get("/")
async def root():
    return {"message": "Welcome to the Wallet API!"}

# 1) List Users API
@app.get("/users/", response_model=List[schemas.UserWalletDetails], summary="List all users with their wallet balance")
def list_users(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    users = db.query(models.User).offset(skip).limit(limit).all()
    return users

# Helper to create a user (for initial data or testing)
@app.post("/users/", response_model=schemas.User, summary="Create a new user")
def create_user(user: schemas.UserCreate, db: Session = Depends(get_db)):
    db_user = models.User(name=user.name, email=user.email, phone=user.phone)
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user

# 2) Update Wallet API
@app.put("/users/{user_id}/wallet", response_model=schemas.UserWalletDetails, summary="Add or update an amount in a user's wallet")
def update_wallet(user_id: int, wallet_update: schemas.WalletUpdate, db: Session = Depends(get_db)):
    db_user = db.query(models.User).filter(models.User.id == user_id).first()
    if db_user is None:
        raise HTTPException(status_code=404, detail="User not found")

    # Update wallet balance
    db_user.wallet_balance += wallet_update.amount

    # Create a transaction record
    transaction_type = "credit" if wallet_update.amount >= 0 else "debit"
    db_transaction = models.Transaction(
        user_id=user_id,
        amount=wallet_update.amount,
        transaction_type=transaction_type
    )
    db.add(db_transaction)

    db.commit()
    db.refresh(db_user)
    db.refresh(db_transaction) # Refresh transaction to get its ID and timestamp

    return db_user

# 3) Fetch Transactions API
@app.get("/users/{user_id}/transactions", response_model=List[schemas.Transaction], summary="Fetch all wallet transactions for a specific user")
def fetch_transactions(user_id: int, skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    db_user = db.query(models.User).filter(models.User.id == user_id).first()
    if db_user is None:
        raise HTTPException(status_code=404, detail="User not found")

    transactions = db.query(models.Transaction).filter(models.Transaction.user_id == user_id).offset(skip).limit(limit).all()
    return transactions