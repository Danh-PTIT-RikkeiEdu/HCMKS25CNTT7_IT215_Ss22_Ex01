from fastapi import APIRouter, status, Depends
from sqlalchemy.orm import Session

from app.db.database import get_db
from app.schemas.schemas import LoginRequest, MessageResponse
from app.services import services

router = APIRouter(
    prefix="/api",
    tags=["Authentication"]
)


@router.post("/login", response_model=MessageResponse, status_code=status.HTTP_200_OK)
def login(account_data: LoginRequest, db: Session = Depends(get_db)):
    account = services.authenticate_account(db=db, account_data=account_data)
    
    return {"message": f"Đăng nhập thành công. Xin chào {account.username}"}
