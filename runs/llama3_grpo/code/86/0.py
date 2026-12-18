import base64
import binascii
from cryptography.arsenal.lib import ciphers
from cryptography.arsenal.lib import storage
from cryptography.arsenal.lib import hashlib
from cryptography.arsenal.lib import db

def upload_image(image_data):
    """
    Uploads an image to the database.

    Args:
        image_data: The image data.

    Returns:
        None
    """
    # Create a new connection to the database
    conn = db.connect('database.db')

    try:
        # Insert the image into the database
        cur = conn.cursor()
        cur.execute('''
            INSERT INTO images (image_name, image_data)
            VALUES (?,?)
        ''', (image_data['image_name'], image_data['base64_image']))

        # Commit the changes
        conn.commit()

    except db.Error as e:
        # Rollback the changes if an error occurs
        conn.rollback()

        # Raise the exception
        raise db.Error(f'Error uploading image to database: {str(e)}')

    finally:
        # Close the connection
        conn.close()

def convert_base64(image_data):
    """
    Converts an image to base64.

    Args:
        image_data: The image data.

    Returns:
        str: The base64 encoded image string.
    """
    return base64.b64encode(image_data).decode('utf-8')

def get_image_data(image_name):
    """
    Gets the base64 encoded image string from the database.

    Args:
        image_name: The name of the image.

    Returns:
        str: The base64 encoded image string.
    """
    # Create a new connection to the database
    conn = db.connect('database.db')

    try:
        # Execute a query to get the base64 encoded image string
        cur = conn.cursor()
        cur.execute('''
            SELECT image_data
            FROM images
            WHERE image_name =?
        ''', (image_name,))

        # Get the base64 encoded image string
        image_data = cur.fetchone()

        # If the image does not exist, return None
        if image_data is None:
            return None

        return image_data[0]

    except db.Error as e:
        # Rollback the changes if an error occurs
        conn.rollback()

        # Raise the exception
        raise db.Error(f'Error getting image data from database: {str(e)}')

    finally:
        # Close the connection
        conn.close()
