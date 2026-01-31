from fastapi import FastAPI, Depends
from app.routers import ml
from app.middlewares.request_validation import validate_request_data
from app.core.config import settings
from app.db.database import SessionLocal, engine
from app.db.base import Base


def create_tables():
    Base.metadata.create_all(bind=engine)

def startup_application():
    app = FastAPI()
    create_tables()
    return app

app = startup_application()

app.include_router(router=ml.router, prefix="/api/v1")


app.get("/")
def read_root():
    return {"Hello": "World"}