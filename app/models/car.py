from sqlalchemy import Column, Integer, String, Float
from app.db.base import Base 

class Car(Base):
    __tablename__ = "cars"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String(100), nullable=False)
    mileage= Column(Integer, nullable=False)
    registration_year = Column(Integer, nullable=False)
    previous_owners = Column(Integer, nullable=False)
    fuel_type = Column(String(50), nullable=False)
    body_type = Column(String(50), nullable=False)
    engine = Column(String(50),  nullable=False)
    gearbox = Column(String(50), nullable=False)
    doors = Column(Integer, nullable=False)
    seats = Column(Integer, nullable=False)
    emission_class = Column(String(50), nullable=False)
    estimated_price = Column(Float, nullable=True)  # This field can store the predicted price
