import base64

def upload_image(image_path):
    # Read the image file
    with open(image_path, "rb") as image_file:
        # Encode the image in base64
        encoded_string = base64.b64encode(image_file.read())
    
    # Write the encoded string to a file
    with open("encoded_image.txt", "wb") as output_file:
        output_file.write(encoded_string)

# Example usage
upload_image("path_to_your_image.jpg")
