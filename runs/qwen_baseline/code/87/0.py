import base64

def upload_image(image_path, output_file):
    # Read the image file in binary mode
    with open(image_path, 'rb') as image_file:
        # Encode the image using base64
        encoded_image = base64.b64encode(image_file.read())
    
    # Write the encoded image to a file
    with open(output_file, 'wb') as output:
        output.write(encoded_image)

# Example usage
upload_image('path/to/your/image.jpg', 'encoded_image.txt')
