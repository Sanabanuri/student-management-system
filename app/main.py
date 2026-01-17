from fastapi import FastAPI
from app.database.database import engine
from app.models.student import Student
from sqlmodel import SQLModel
from app.routers.student import router as student_router
from app.routers.auth import router as auth_router

SQLModel.metadata.create_all(engine)

app = FastAPI()

@app.on_event("startup")
def startup():
    SQLModel.metadata.create_all(engine)

@app.get("/")
def read_root():
    return {"message": "API is running"}

app.include_router(student_router)
app.include_router(auth_router)
