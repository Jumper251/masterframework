from fastapi import FastAPI, Body
from pydantic import BaseModel
from sqlalchemy import create_engine, Column, Float, DateTime
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
import datetime

# Initialize the database
SQLALCHEMY_DATABASE_URL = "sqlite:///sensor.db"  # replace with your actual database URL
engine = create_engine(SQLALCHEMY_DATABASE_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Define the database model
Base = declarative_base()

class SensorReading(Base):
    __tablename__ = "sensor_readings"
    id = Column(Integer, primary_key=True, index=True)
    temperature = Column(Float, nullable=False)
    date = Column(DateTime, nullable=False, index=True)

# Define the API
app = FastAPI()

# Define the payload model
class LocationData(BaseModel):
    latitude: float
    longitude: float
    date: datetime.date

# Define the function to get temperature for a location
@app.post("/api/temperature_for_location")
async def temperature_for_location(payload: LocationData = Body(...)):
    # Create a database session
    db = SessionLocal()

    # Get the date from the payload
    date = datetime.date.fromisoformat(payload.date)

    # Query the database for the temperature
    result = db.query(SensorReading).filter(SensorReading.date == date).first()

    # Return the temperature if found, otherwise return None
    if result:
        return {"temperature": result.temperature}
    else:
        return {"temperature": None}

    # Close the database session
    finally:
        db.close()
