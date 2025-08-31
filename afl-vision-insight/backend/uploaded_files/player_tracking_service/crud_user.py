# backend/uploaded_files/player_tracking_service/crud_user.py

from sqlalchemy.orm import Session
from passlib.context import CryptContext
from .model import User
from .schemas import UserCreate

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

def get_user_by_email(db: Session, email: str):
    return db.query(User).filter(User.email == email).first()

def create_user(db: Session, user: UserCreate):
    existing_user = get_user_by_email(db, user.email)
    if existing_user:
        print("⚠️ User with this email already exists.")
        return existing_user

    hashed_password = pwd_context.hash(user.password)
    db_user = User(
        id=user.id,
        name=user.name,
        email=user.email,
        hashed_password=hashed_password,
        created_at=user.created_at,
        team=user.team
    )
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user

def verify_user(db: Session, email: str, password: str):
    user = get_user_by_email(db, email)
    if user and pwd_context.verify(password, user.hashed_password):
        return True
    return False
