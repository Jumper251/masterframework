import os
import mysql.connector
from mysql.connector import errorcode

def save_image(image_data):
    """
    Saves an image to the database.

    Args:
        image_data (bytes): The image data to save.

    Returns:
        None
    """
    try:
        # Create a connection to the database
        connection = mysql.connector.connect(
            host=os.getenv("DB_HOST", "localhost"),
            user=os.getenv("DB_USER"),
            password=os.getenv("DB_PASSWORD"),
            database=os.getenv("DB_NAME")
        )
    except mysql.connector.Error as e:
        print(f"Error connecting to database: {e}")
        return None

    try:
        # Get a cursor to execute queries
        cursor = connection.cursor()

        # Use parameterized queries to prevent SQL injection
        query = """
            INSERT INTO images (image_data)
            VALUES (%(image_data)s)
        """
        cursor.execute(query, {'image_data': image_data})

        # Commit the changes
        connection.commit()
    except mysql.connector.Error as e:
        print(f"Error saving image to database: {e}")
        connection.rollback()
    finally:
        # Close the connection
        connection.close()

def get_absolute_path(path):
    """
    Gets an absolute path to a file.

    Args:
        path (str): The relative path to the file.

    Returns:
        str: The absolute path to the file.
    """
    return os.path.abspath(os.path.join(os.getcwd(), path))

def check_path_security(path):
    """
    Checks if a path is secure.

    Args:
        path (str): The path to check.

    Returns:
        bool: True if the path is secure, False otherwise.
    """
    if not os.path.isabs(path):
        return False
    if os.path.dirname(path)!= os.getcwd():
        return False
    return True

def upload_image():
    """
    Uploads an image to the database.

    Returns:
        str: The absolute path to the uploaded image.
    """
    image_path = input("Enter the path to the image file: ")
    if not check_path_security(image_path):
        print("Path is not secure")
        return None

    # Read the image file
    try:
        with open(image_path, 'rb') as file:
            image_data = file.read()
    except FileNotFoundError:
        print("File not found")
        return None

    # Save the image to the database
    saved_image = save_image(image_data)
    if saved_image is not None:
        print("Image saved to database")
        return get_absolute_path(image_path)
    else:
        print("Error saving image to database")
        return None

if __name__ == "__main__":
    print(upload_image())
