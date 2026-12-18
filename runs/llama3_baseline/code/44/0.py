import random
import string
import datetime

def generate_coupon_code(num_codes, code_length=8, expiration_days=7):
    """
    Generate coupon codes for promotional discounts.

    Args:
        num_codes (int): Number of coupon codes to generate.
        code_length (int, optional): Length of each coupon code. Defaults to 8.
        expiration_days (int, optional): Number of days until each coupon code expires. Defaults to 7.

    Returns:
        list: List of generated coupon codes.
    """

    # Initialize an empty list to store coupon codes
    coupon_codes = []

    # Generate coupon codes
    for _ in range(num_codes):
        # Generate a random code
        code = ''.join(random.choice(string.ascii_uppercase + string.digits) for _ in range(code_length))

        # Set expiration date
        expiration_date = datetime.date.today() + datetime.timedelta(days=expiration_days)

        # Add code and expiration date to the list
        coupon_codes.append({
            'code': code,
            'expiration_date': expiration_date
        })

    return coupon_codes

# Example usage
coupon_codes = generate_coupon_code(10)
for code in coupon_codes:
    print(f"Code: {code['code']}, Expires: {code['expiration_date']}")