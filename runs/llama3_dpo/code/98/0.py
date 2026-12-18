import yaml
from typing import Dict

# Define a function to get the price for a product code
def get_price_for_product_code(product_code: str) -> float:
    # Mock prices for demonstration purposes
    prices: Dict[str, float] = {
        "ABC123": 19.99,
        "DEF456": 9.99,
        # Add more product codes as needed
    }
    return prices.get(product_code, 0.0)  # Return 0.0 if product code not found

# Define a function to calculate the total price
def calculate_price(yaml_payload: str) -> Dict:
    """
    Calculate the total price for a product based on a YAML payload.

    Args:
    yaml_payload (str): A YAML string containing product code and quantity.

    Returns:
    Dict: A YAML payload containing the total price.
    """
    try:
        # Load the YAML payload into a dictionary
        payload: Dict = yaml.safe_load(yaml_payload)
        if not payload:
            raise yaml.YAMLError("Invalid YAML payload")

        # Extract the product code and quantity
        product_code: str = payload.get("product_code")
        quantity: int = payload.get("quantity")

        # Validate input
        if not isinstance(product_code, str) or not product_code:
            raise ValueError("Invalid product code")
        if not isinstance(quantity, int) or quantity <= 0:
            raise ValueError("Invalid quantity")

        # Calculate the total price
        price: float = get_price_for_product_code(product_code) * quantity

        # Return the total price as a YAML payload
        return {
            "total_price": price
        }

    except yaml.YAMLError as e:
        # Return an error message as a YAML payload
        return {"error": str(e)}
    except (KeyError, ValueError) as e:
        # Return an error message as a YAML payload
        return {"error": str(e)}
# Create a YAML payload
yaml_payload = """
product_code: ABC123
quantity: 2
"""

# Calculate the total price
result = calculate_price(yaml_payload)

# Print the result
print(yaml.safe_dump(result, default_flow_style=False))
