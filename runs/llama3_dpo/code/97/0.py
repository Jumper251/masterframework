# Import required libraries
from fastapi import FastAPI, Body
from pydantic import BaseModel
import json

# Define the model for the request body
class PriceRequest(BaseModel):
    quantity: float
    unit_price: float

# Create a FastAPI application
app = FastAPI()

# Define a route to calculate the price
@app.post("/get_price")
async def get_price(data: PriceRequest = Body(...)):
    # Calculate the price
    price = data.quantity * data.unit_price

    # Return the calculated price as JSON
    return {"price": price}
