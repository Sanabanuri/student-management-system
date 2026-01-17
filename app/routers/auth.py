from fastapi import APIRouter, Depends, HTTPException, status
from sqlmodel import Session, select

from app.database.database import get_session
from app.models.user import User
from app.schemas.user import UserCreate, UserRead
from app.core.security import hash_password
from app.schemas.user import UserLogin
from app.core.security import verify_password
from datetime import datetime, timedelta
from jose import jwt


router = APIRouter(prefix="/auth", tags=["auth"])

@router.post("/signup", status_code=status.HTTP_201_CREATED)
def signup(user_data: UserCreate, db: Session = Depends(get_session)):

    statement = select(User).where(User.email == user_data.email)
    existing_user = db.exec(statement).first()

    if existing_user:
        raise HTTPException(status_code=400, detail="Email already registered")

    hashed_password = hash_password(user_data.password)
    
    user = User(email=user_data.email, password=hashed_password)

    db.add(user)
    db.commit()
    db.refresh(user)
    return user


SECRET_KEY = "abc123"
ALGORITHM = "HS256"

@router.post("/login")
def login(user_data: UserLogin, db: Session = Depends(get_session)):

    user = db.query(User).filter(User.email == user_data.email).first()

    if user is None:
        raise HTTPException(status_code=404, detail="User not found")

    if not verify_password(user_data.password, user.password):
        raise HTTPException(status_code=401, detail="Invalid password")

    payload = {
        "sub": user.email,
        "exp": datetime.utcnow() + timedelta(minutes=30)
    }

    token = jwt.encode(payload, SECRET_KEY, algorithm=ALGORITHM)

    return {
        "access_token": token,
        "token_type": "bearer"
    }

    
