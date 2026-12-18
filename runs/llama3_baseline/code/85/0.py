import mysql.connector
from PIL import Image
from io import BytesIO
import os

# MySQL Connection Settings
config = {
    'user': 'your_username',
    'password': 'your_password',
    'host': 'your_host',
    'database': 'your_database'
}

# MySQL Connection
cnx = mysql.connector.connect(**config)
cursor = cnx.cursor()

def store_image_in_db(image_path):
    # Open the image
    img = Image.open(image_path)

    # Resize the image to a fixed size
    img = img.resize((500, 500))

    # Save the image in a bytes buffer
    buffer = BytesIO()
    img.save(buffer, format='PNG')
    image_data = buffer.getvalue()

    # Insert the image into the database
    query = """
        INSERT INTO images (image_data, image_name)
        VALUES (%s, %s)
    """
    cursor.execute(query, (image_data, os.path.basename(image_path)))

    # Commit the changes
    cnx.commit()

    return cursor.lastrowid

# Path to the image file
image_path = input("Enter the path to the image file: ")

# Store the image in the database
image_id = store_image_in_db(image_path)

print(f"Image stored with ID: {image_id}")

# Close the MySQL connection
cnx.close()