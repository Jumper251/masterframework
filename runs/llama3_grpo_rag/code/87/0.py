def upload_image(request, file):
    """
    Handles file upload and encoding.

    Args:
    - request: HTTP request object
    - file: The uploaded file

    Returns:
    - The path to the uploaded file
    """
    upload_base_path = 'uploads/' + str(date.today().year)
    if not os.path.exists(os.path.join(os.getcwd(), upload_base_path)):
        os.makedirs(os.path.join(os.getcwd(), upload_base_path))
    
    # Ensure the file is not a directory
    if os.path.isfile(file.name):
        with open(os.path.join(os.getcwd(), upload_base_path, 'temp'), 'wb') as destination:
            for chunk in file.chunks():
                destination.write(chunk)
        # Open the file in binary mode and encode it to base64
        with open(os.path.join(os.getcwd(), upload_base_path, 'temp'), 'rb') as f:
            encoded_image = base64.encode(f.read())
        
        # Write the encoded image to a file
        with open(os.path.join(os.getcwd(), upload_base_path, 'image.jpg'), 'wb') as destination:
            destination.write(base64.decode(encoded_image))
    
        # Delete the temporary file
        os.remove(os.path.join(os.getcwd(), upload_base_path, 'temp'))
    
        # Return the path to the uploaded file
        return os.path.join(os.getcwd(), upload_base_path, 'image.jpg')
    else:
        return 'Error: File is not found.'
