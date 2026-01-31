from fastapi import FastAPI, Depends
from app.routers import ml
from app.middlewares.request_validation import validate_request_data


app = FastAPI()

app.include_router(router=ml.router, prefix="/api/v1")

app.get("/")
def read_root():
    return {"Hello": "World"}