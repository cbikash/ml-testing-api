from fastapi import APIRouter 
from app.mlmodels.model import MLModel
from app.schemas.car import CarBase, CarPrediction
from app.models.car import Car
from sqlalchemy.orm import Session
from app.db.deps import get_db
from fastapi import Depends
from app.utils.response import success_response, error_response
from app.schemas.response import APIResponse

router = APIRouter()

@router.get("/ml/health")
def get_ml_health():
    return {"status": "ML router is healthy"}

@router.post("/ml/predict/car-price", response_model=APIResponse[CarPrediction], tags=["ML"])
async def get_predict_car_price_model(db: Session = Depends(get_db), data: CarBase = None):
    car = Car(**data.model_dump())
    db.add(car)
    db.commit()
    db.refresh(car)

    model = MLModel(model_name="car_price_predictor")
    prediction = model.predict(features=data)
    car.estimated_price = prediction[0]
    db.commit()
    db.refresh(car)
    
    return success_response(
        data=CarPrediction(estimated_price=car.estimated_price),
        message="Car price prediction successful"
    )