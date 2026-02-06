from sqlalchemy.orm import Session
from app.models.user import User
from app.schemas.user import UserCreate, UserLogin
from app.repositories.user import (
    get_user_by_email,
    create_user,
)
from app.core.security import verify_password


def register_user(db: Session, user: UserCreate) -> User:
    existing_user = get_user_by_email(db, user.email)
    if existing_user:
        raise ValueError("Email already registered")
    return create_user(db, user)


def login_user(db: Session, credentials: UserLogin) -> User | None:
    user = get_user_by_email(db, credentials.email)
    if not user or not verify_password(credentials.password, user.hashed_password):
        return None
    return user
