import base64
import os
from typing import Dict
from your_database_module import Database  # Replace with your actual database module

def upload_image(image_file: bytes, image_name: str) -> None:
    """
    Uploads an image to the database.

    Args:
    - image_file: The file object of the uploaded image
    - image_name: The name of the uploaded image
    """
    # Read the image file
    image_data = image_file.read()

    # Convert the image to base64
    encoded_image = base64.b64encode(image_data)

    # Convert the base64 bytes to a string
    encoded_image_str = encoded_image.decode('utf-8')

    # Insert the image name and base64 string into the database
    database = Database()  # Initialize your database object
    database.insert_image(image_name, encoded_image_str)
