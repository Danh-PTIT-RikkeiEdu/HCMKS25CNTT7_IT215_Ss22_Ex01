from sqlalchemy.orm import Session
from fastapi import HTTPException, status
from app.schemas.schemas import RegisterRequest, LoginRequest
from app.models.account import Account
from app.core.security import hash_password, verify_password


def create_account(db: Session, account_data: RegisterRequest):
    existing_account = db.query(Account).filter(Account.username == account_data.username).first()
    if existing_account:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Tên tài khoản đã tồn tại"
        )

    hashed_password = hash_password(account_data.password)

    new_account = Account(
        username = account_data.username,
        hashed_password = hashed_password
    )

    db.add(new_account)
    db.commit()
    db.refresh(new_account)

    return new_account


def authenticate_account(db: Session, account_data: LoginRequest):
    existing_account = db.query(Account).filter(Account.username == account_data.username).first()

    hashed_password = (
        str(existing_account.hashed_password)
        if existing_account
        else "$2b$12$CwTycUXWue0Thq9StjUM0uJ8Q0uZ9x3k3g3v9k9k9k9k9k9k9k9k9"
    )

    password_ok = verify_password(account_data.password, hashed_password)

    if not existing_account or not password_ok:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid username or password"
        )

    return existing_account