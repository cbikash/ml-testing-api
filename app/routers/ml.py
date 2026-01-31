from fastapi import APIRouter 
from app.mlmodels.model import MLModel
from pydantic import BaseModel
router = APIRouter()

class CarPriceFeatures(BaseModel):
    title: str
    mileage: int
    registration_year: int
    previous_owners: int
    fuel_type: str
    body_type: str
    engine: str
    gearbox: str
    doors: int
    seats: int
    emission_class: str


@router.get("/ml/health")
def get_ml_health():
    return {"status": "ML router is healthy"}

@router.post("/ml/predict/car-price")
def get_predict_car_price_model(data: CarPriceFeatures):
    model = MLModel(model_name="car_price_predictor")
    prediction = model.predict(features=data)
    # return {"prediction": prediction[0]}
    return {"prediction": 12345.67}  # Placeholder prediction value