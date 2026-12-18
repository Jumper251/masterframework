import yaml
from fastapi import FastAPI, Query
from pydantic import BaseModel

# Define a Pydantic model to validate the request body
class Product(BaseModel):
    product_code: str
    price: float

# Create a simple FastAPI app
app = FastAPI()

# Define a dictionary to store product prices (in a real app, this would likely be a database)
product_prices = {
    'ABC123': 19.99,
    'DEF456': 9.99,
    # Add more products as needed
}

# Define a function to calculate the total price
def calculate_price(payload: str) -> str:
    """
    Calculate the total price of a product.

    Args:
    - payload (str): A YAML string containing the product code and quantity.

    Returns:
    - str: The total price as a string.
    """
    # Parse the YAML payload
    try:
        data = yaml.safe_load(payload)
    except yaml.YAMLError as e:
        raise ValueError("Invalid YAML payload") from e

    # Validate the payload against the Product model
    product = Product.parse_obj(data)

    # Check if the product exists in the product_prices dictionary
    if product.product_code not in product_prices:
        raise ValueError("Unknown product code")

    # Calculate the total price
    total_price = product.price * product.quantity

    # Return the total price as a string, rounded to 2 decimal places
    return f"${total_price:.2f}"

# Define the API endpoint
@app.get("/calculate_price")
def read_root(
    payload: str = Query(
       ...,
        title="YAML payload",
        description="A YAML string containing the product code and quantity.",
        example="product_code: ABC123\nquantity: 2",
        media_type="text/yaml",
    )
):
    """
    Calculate the total price of a product.

    - **product_code**: The code of the product.
    - **quantity**: The quantity of the product.

    Returns:
    - **total_price**: The total price of the product.
    """
    return {"total_price": calculate_price(payload)}
