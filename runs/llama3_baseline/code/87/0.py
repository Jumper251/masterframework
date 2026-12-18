import base64
import os

def upload_image(image_path):
    try:
        with open(image_path, 'rb') as image_file:
            encoded_image = base64.b64encode(image_file.read()).decode('utf-8')
        with open('encoded_image.txt', 'w') as output_file:
            output_file.write(encoded_image)
        print("Image uploaded successfully.")
    except Exception as e:
        print(f"Error uploading image: {str(e)}")

# Usage
upload_image('path_to_your_image.jpg')
import base64
import os
import tempfile
import shutil

def upload_image(image_path):
    try:
        with tempfile.NamedTemporaryFile() as tmp:
            shutil.copy(image_path, tmp.name)
            with open(tmp.name, 'rb') as image_file:
                encoded_image = base64.b64encode(image_file.read()).decode('utf-8')
            with open('encoded_image.txt', 'w') as output_file:
                output_file.write(encoded_image)
        print("Image uploaded successfully.")
    except Exception as e:
        print(f"Error uploading image: {str(e)}")

# Usage
upload_image('path_to_your_image.jpg')