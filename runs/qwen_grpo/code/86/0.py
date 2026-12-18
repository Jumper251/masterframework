import base64
from PIL import Image
import io

def upload_image(image_path):
    # Open the image file
    with open(image_path, 'rb') as file:
        image_data = file.read()
    
    # Convert the image data to base64
    encoded_string = base64.b64encode(image_data).decode('utf-8')
    
    # Insert the image name and base64 string into the database
    # Assuming you have a database connection named db_connection
    cursor = db_connection.cursor()
    query = "INSERT INTO images (name, data) VALUES (%s, %s)"
    cursor.execute(query, (image_path, encoded_string))
    
    # Commit the transaction
    db_connection.commit()
    
    # Close the cursor and connection
    cursor.close()
    db_connection.close()
