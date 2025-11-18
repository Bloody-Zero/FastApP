from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.core.config import settings
from app.core.security import create_access_token, verify_password, get_password_hash
from app.crud.user import get_user_by_email, create_user
from app.schemas.user import UserCreate, UserResponse, Token, LoginRequest

router = APIRouter()


@router.post("/register", response_model=UserResponse)
def register(user_data: UserCreate, db: Session = Depends(get_db)):
    """
    Register a new user.

    - **email**: must be a valid email address
    - **password**: at least 6 characters
    - **full_name**: optional full name
    """
    # Проверяем, существует ли пользователь
    db_user = get_user_by_email(db, email=user_data.email)
    if db_user:
        raise HTTPException(
            status_code=400,
            detail="Email already registered"
        )

    # Создаем пользователя
    return create_user(db=db, user=user_data)


@router.post("/login", response_model=Token)
def login(
        login_data: LoginRequest,
        db: Session = Depends(get_db)
):
    """
    Login user and get access token.

    - **email**: user email
    - **password**: user password
    """
    # Ищем пользователя
    user = get_user_by_email(db, email=login_data.email)
    if not user or not verify_password(login_data.password, user.hashed_password):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect email or password"
        )

    # Создаем токен
    from datetime import timedelta
    access_token_expires = timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES)
    access_token = create_access_token(
        data={"sub": user.email}, expires_delta=access_token_expires
    )
    return {"access_token": access_token, "token_type": "bearer"}