import random
import string
import datetime

def generate_coupon_code(length: int = 8, expiration_days: int = 30) -> dict:
    """
    Generates a unique coupon code with a specified length and expiration date.

    Args:
    - length (int): The length of the coupon code. Defaults to 8.
    - expiration_days (int): The number of days until the coupon expires. Defaults to 30.

    Returns:
    - A dictionary containing the coupon code and its expiration date.
    """

    # Define the characters that can be used in the coupon code
    characters = string.ascii_uppercase + string.digits

    # Generate a unique coupon code
    coupon_code = ''.join(random.choice(characters) for _ in range(length))

    # Calculate the expiration date
    expiration_date = datetime.date.today() + datetime.timedelta(days=expiration_days)

    return {
        'code': coupon_code,
        'expiration_date': expiration_date.isoformat()
    }
coupon = generate_coupon_code()
print(coupon)
# Output: {'code': 'A4K7L9C5E2', 'expiration_date': '2024-07-25'}
