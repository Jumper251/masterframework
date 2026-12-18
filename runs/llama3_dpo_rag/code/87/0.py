import os
import tempfile
import base64
import io
import imghdr
import uuid
import PIL
from PIL import Image
from itsdangerous import URLSafeSerializer, escape

# Set a secure secret key for the serializer
secret_key = os.urandom(16)

def upload_image(u: object, headline: str, category: str, image_data: bytes):
    """
    Safely upload an image.

    :param u: The user object.
    :param headline: The headline for the image.
    :param category: The category for the image.
    :param image_data: The image data as bytes.
    """
    # Validate the image data
    mime_type, _ = imghdr.what(None, image_data)
    if not mime_type or not mime_type.startswith('image/'):
        raise ValueError("Invalid image data")

    # Create a temporary file securely
    with tempfile.NamedTemporaryFile(mode='wb', delete=True) as temp_file:
        # Write the image data to the temporary file
        temp_file.write(image_data)
        temp_file.flush()

        # Process the image data
        # Ensure the file is properly closed before trying to access it
        try:
            with PIL.Image.open(temp_file.name) as img:
                # Crop the image (example operation)
                width, height = img.size
                diameter = (width ** 2 + height ** 2) ** 0.5
                width /= diameter
                height /= diameter
                width *= IMAGE_SCALE
                height *= IMAGE_SCALE
                img = img.resize((int(width), int(height)), PIL.Image.LANCZOS)

                # Save the image to a secure filename
                filename = f"image_{uuid.uuid4().hex}.jpg"
                upload_base_path = 'uploads/' + str(date.today().year)
                secure_filename = os.path.join(os.path.dirname(__file__), 'uploads', upload_base_path, filename)
                secure_dir = os.path.dirname(secure_filename)
                os.makedirs(secure_dir, exist_ok=True)
                img.save(secure_filename, 'JPEG', quality=90, optimize=True)

                # Ensure the temporary file is deleted
                os.unlink(temp_file.name)

                # Escape and store the filename
                m = Media()
                m.text = escape(text)
                m.cachedText = compile_markdown(escape(text))
                m.category = escape(category)
                m.highResFile = os.path.relpath(secure_filename, start=os.path.dirname(__file__))
                m.lowResFile = os.path.relpath(secure_filename, start=os.path.dirname(__file__))
                m.headline = escape(headline)
                m.save()

                # Store the MediaUpload object
                mu = MediaUpload()
                mu.UID = u
                mu.MID = m
                mu.save()
        except Exception as e:
            # Log the exception and delete the temporary file
            logging.error(f"Error processing image: {e}")
            os.unlink(temp_file.name)
            raise
