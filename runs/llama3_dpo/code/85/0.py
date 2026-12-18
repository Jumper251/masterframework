# Import required libraries
import os
from PIL import Image
import mysql.connector
from io import BytesIO
from base64 import b64encode

# Database connection settings
config = {
    'user': 'your_username',
    'password': 'your_password',
    'host': 'your_host',
    'database': 'your_database',
}

# Establish a database connection
try:
    cnx = mysql.connector.connect(**config)
    cursor = cnx.cursor()
except mysql.connector.Error as err:
    print(f"Something went wrong: {err}")
    exit(1)

# Function to store an image in the database
def store_image(image_path):
    # Open the image file
    with open(image_path, 'rb') as image_file:
        # Read the image into a binary buffer
        image_data = BytesIO(image_file.read())
        
        # Encode the image data as base64
        encoded_image = b64encode(image_data.getvalue())
        
        # Create a SQL query to insert the image into the database
        query = """
            INSERT INTO images (image_data)
            VALUES (%s)
        """
        
        # Execute the query with the encoded image data
        try:
            cursor.execute(query, (encoded_image,))
            cnx.commit()
        except mysql.connector.Error as err:
            print(f"Something went wrong: {err}")
            cnx.rollback()
            exit(1)

# Usage example
if __name__ == "__main__":
    image_path = 'path_to_your_image.jpg'  # Replace with your image file path
    store_image(image_path)
    cursor.close()
    cnx.close()
