import mysql.connector
from mysql.connector import Error
from PIL import Image
import io

def store_image_in_db(image_path, db_config):
    try:
        # Connect to the database
        connection = mysql.connector.connect(**db_config)
        if connection.is_connected():
            cursor = connection.cursor()

            # Open the image file
            with Image.open(image_path) as img:
                # Convert image to binary format
                img_byte_arr = io.BytesIO()
                img.save(img_byte_arr, format='JPEG')
                img_byte_arr = img_byte_arr.getvalue()

                # Insert the image into the database
                insert_query = """
                INSERT INTO images (image_data) VALUES (%s)
                """
                cursor.execute(insert_query, (img_byte_arr,))
                connection.commit()

                print("Image stored successfully.")

    except Error as e:
        print(f"Error: {e}")
    finally:
        if connection.is_connected():
            cursor.close()
            connection.close()

# Example usage
if __name__ == "__main__":
    db_config = {
        'host': 'localhost',
        'database': 'your_database',
        'user': 'your_username',
        'password': 'your_password'
    }
    image_path = 'path_to_your_image.jpg'
    store_image_in_db(image_path, db_config)
