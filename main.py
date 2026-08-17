from fastapi import FastAPI

from app.db.database import Base, engine
from app.routers import account, auth

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Auth Service")

app.include_router(account.router)
app.include_router(auth.router)


@app.get("/")
def root():
    return {"status": "ok"}
