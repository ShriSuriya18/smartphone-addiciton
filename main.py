from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session
from auth import simple_login

import models
import database
import crud
import schemas

from restrictions import get_limits, check_restriction

# Create tables
models.Base.metadata.create_all(bind=database.engine)

app = FastAPI()


# DB connection
def get_db():
    db = database.SessionLocal()
    try:
        yield db
    finally:
        db.close()


# Home route
@app.get("/")
def home():
    return {"message": "Smartphone Addiction System Running"}


# Create user
@app.post("/user/")
def create_user(user: schemas.UserCreate, db: Session = Depends(get_db)):
    new_user = crud.create_user(db, user.name, user.age)
    age_group = crud.get_age_group(user.age)

    return {
        "user": new_user,
        "age_group": age_group
    }


# Usage API
@app.post("/usage/")
def add_usage(usage: schemas.UsageCreate, db: Session = Depends(get_db)):

    # Get user
    user = db.query(models.User).filter(models.User.id == usage.user_id).first()

    if not user:
        return {"error": "User not found"}

    # Age group
    age_group = crud.get_age_group(user.age)

    # ML prediction
    addiction = crud.check_addiction(usage.time_spent)

    # Restriction logic
    limit = get_limits(age_group)
    status = check_restriction(usage.time_spent, limit)

    # Save usage
    result = crud.add_usage(
        db,
        usage.user_id,
        usage.app_name,
        usage.time_spent,
        addiction,
        status
    )

    return {
        "data": result,
        "addiction_level": addiction,
        "age_group": age_group,
        "limit": limit,
        "status": status
    }


# History API
@app.get("/history/{user_id}")
def get_history(user_id: int, db: Session = Depends(get_db)):
    data = db.query(models.Usage).filter(models.Usage.user_id == user_id).all()
    return data
@app.post("/login/")
def login(username: str, password: str):
    simple_login(username, password)
    return {"message": "Login successful"}