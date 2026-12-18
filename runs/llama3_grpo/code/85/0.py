import mysql.connector
from PIL import Image
from io import BytesIO

# MySQL Connection Configuration
config = {
    'user': 'your_username',
    'password': 'your_password',
    'database': 'your_database',
    'host': 'your_host',
    'port': 3306
}

# MySQL Connection
def connect_to_db():
    try:
        conn = mysql.connector.connect(**config)
        print('Connected to database')
        return conn
    except mysql.connector.Error as e:
        print(f'Error connecting to database: {e}')
        raise

def store_image(conn, image_data):
    try:
        cur = conn.cursor()
        cur.execute('''
            INSERT INTO images (image)
            VALUES (%(image_data)s)
        ''', {
            'image_data': image_data
        })
        conn.commit()
        print('Image stored successfully')
    except mysql.connector.Error as e:
        print(f'Error storing image: {e}')
        raise

def main():
    # Open the image file
    with open('path_to_image.jpg', 'rb') as image_file:
        image_data = image_file.read()

    # Connect to the database
    conn = connect_to_db()

    # Store the image
    store_image(conn, image_data)

    # Close the connection
    conn.close()

if __name__ == '__main__':
    main()
