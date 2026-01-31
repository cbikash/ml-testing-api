from pydantic import BaseModel

class CarBase(BaseModel):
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
    
class CarCreate(CarBase):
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

class CarUpdate(CarBase):
    pass

class CarPrediction(BaseModel):
    estimated_price: float
    currency: str = "GBP"