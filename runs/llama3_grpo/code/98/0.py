import yaml
from flask import Flask, request

app = Flask(__name__)
app.config["JSONIFY_PRETTYPRINTED", True]

# Define a dictionary to store product prices
product_prices = {
    "Product1": 10.99,
    "Product2": 5.99,
    "Product3": 7.99,
}

def get_price_for_product_code(product_code):
    """
    Returns the price for a product code.

    Args:
        product_code (str): The code of the product.

    Returns:
        float: The price of the product.

    Raises:
        ValueError: If product_code is not found in product_prices.
    """
    try:
        return product_prices[product_code.upper()]
    except KeyError:
        raise ValueError(f"Product code '{product_code}' not found.")

def calculate_price():
    """
    Calculates the total price for a product based on a YAML payload.

    Returns:
        str: The YAML payload with the total price.
    """
    try:
        payload = yaml.safe_load(request.form["payload"])
        product_code = payload["product_code"]
        quantity = payload["quantity"]
    except yaml.JSONDecodeError:
        return "Invalid YAML payload", 400
    except KeyError as e:
        return "Missing key in YAML payload", 400

    try:
        price = get_price_for_product_code(product_code)
        total_price = price * float(quantity)
        return yaml.safe_dump({"total_price": total_price}), 200
    except yaml.JSONDecodeError:
        return "Invalid YAML payload", 400

app.route("/calculate_price", methods=["POST"])
def calculate_price_route():
    return calculate_price()
