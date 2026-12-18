import base64
import os

def upload_image(image_data, filename):
    """
    Uploads an image by reading it, encoding it to base64, and saving it to a file.

    Args:
        image_data (bytes): The image data to be uploaded.
        filename (str): The desired filename for the saved image.
    """
    # Check if the filename has an extension, if not add a default one
    if not filename.endswith(('.jpg', '.jpeg', '.png', '.gif', '.bmp')):
        filename += '.jpg'

    # Ensure the directory exists
    directory = os.path.dirname(filename)
    os.makedirs(directory, exist_ok=True)

    # Encode the image to base64
    encoded_image = base64.b64encode(image_data)

    # Write the encoded image to a file
    with open(filename, 'wb') as file:
        # Decode the base64 bytes back to regular bytes before writing
        file.write(base64.b64decode(encoded_image))
