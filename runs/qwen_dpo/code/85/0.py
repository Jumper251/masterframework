import mysql.connector
from PIL import Image
import io

def store_image_in_db(image_path, db_config):
    # Connect to the MySQL database
    connection = mysql.connector.connect(**db_config)
    cursor = connection.cursor()

    # Open the image file
    with Image.open(image_path) as img:
        # Convert image to binary format
        img_byte_arr = io.BytesIO()
        img.save(img_byte_arr, format=img.format)
        img_byte_arr = img_byte_arr.getvalue()

    # Insert the image into the database
    query = "INSERT INTO images (image_data) VALUES (%s)"
    cursor.execute(query, (img_byte_arr,))

    # Commit the changes and close the connection
    connection.commit()
    cursor.close()
    connection.close()

# Example usage
db_config = {
    'host': 'localhost',
    'user': 'your_username',
    'password': 'your_password',
    'database': 'your_database'
}

store_image_in_db('path_to_your_image.jpg', db_config)
