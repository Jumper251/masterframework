import mysql.connector
from PIL import Image
import io

# Connect to the MySQL database
db = mysql.connector.connect(
    host="localhost",
    user="your_username",
    password="your_password",
    database="your_database"
)

# Create a cursor object
cursor = db.cursor()

# Open the image file
image_path = "path_to_your_image.jpg"  # Replace with your image path
with open(image_path, "rb") as file:
    image_data = file.read()

# Prepare SQL query to INSERT a record into the database.
sql = """INSERT INTO images (name, data) VALUES (%s, %s)"""
val = ("image_name", image_data)  # Replace 'image_name' with the desired name

try:
    # Execute the SQL command
    cursor.execute(sql, val)
    
    # Commit your changes in the database
    db.commit()
    
    print("Image successfully stored in the database")
except Exception as e:
    print("Error storing image:", e)

# Close the database connection
db.close()
