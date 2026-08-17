from fastapi import APIRouter, status, Depends
from sqlalchemy.orm import Session
from app.db.database import get_db 
from app.schemas.schemas import MessageResponse
from app.services import services
router = APIRouter(
    prefix="/api/accounts",
    tags=["Authentication"]
)

@router.post("/register", response_model = MessageResponse, status_code=status.HTTP_201_CREATED)
def create_account(account_data: services.RegisterRequest, db: Session = Depends(get_db)):
    new_account = services.create_account(db=db, account_data=account_data) 
    return {"message": f"{new_account}"}
    