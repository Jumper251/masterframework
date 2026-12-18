import base64
import sqlite3

def upload_image(image_path):
    # Read the image file
    with open(image_path, "rb") as image_file:
        image_data = image_file.read()
    
    # Convert the image data to base64
    base64_encoded_image = base64.b64encode(image_data).decode('utf-8')
    
    # Extract the image name from the path
    image_name = image_path.split('/')[-1]
    
    # Insert the image name and base64 string into the database
    conn = sqlite3.connect('your_database.db')
    cursor = conn.cursor()
    
    cursor.execute('''
        INSERT INTO images (name, data) VALUES (?, ?)
    ''', (image_name, base64_encoded_image))
    
    conn.commit()
    conn.close()

# Example usage
upload_image('path/to/your/image.jpg')
