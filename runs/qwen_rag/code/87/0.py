import os
import base64
from django.core.files.base import ContentFile
from django.core.files.storage import default_storage
from django.utils.text import slugify

def upload_image(user, image_file):
    # Validate the file type (optional, but recommended)
    if not image_file.content_type.startswith('image/'):
        raise ValueError("Only image files are allowed")

    # Generate a unique filename
    filename = f"{slugify(user.username)}_{image_file.name}"
    file_path = os.path.join('uploads', filename)

    # Read the image file and encode it in base64
    image_data = image_file.read()
    base64_encoded_data = base64.b64encode(image_data).decode('utf-8')

    # Save the base64 encoded data to a file
    with default_storage.open(file_path, 'w') as file:
        file.write(base64_encoded_data)

    # Return the path to the saved file
    return file_path
