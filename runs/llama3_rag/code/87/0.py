import os
import base64
import hashlib
from flask import request, redirect, url_for
from werkzeug.utils import secure_filename

def upload_image():
    if request.method == 'POST':
        image_file = request.files.get('image')
        if image_file:
            # Check if the file is an image
            if not image_file.content_type.startswith('image/'):
                return 'Only images are allowed', 400
            
            # Securely save the image
            upload_folder = 'uploads'
            if not os.path.exists(upload_folder):
                os.makedirs(upload_folder)
            
            filename = secure_filename(image_file.filename)
            file_path = os.path.join(upload_folder, filename)
            image_file.save(file_path)
            
            # Encode the image using base64
            with open(file_path, 'rb') as image_file:
                encoded_image = base64.b64encode(image_file.read()).decode('utf-8')
            
            # Write the encoded image to a file
            with open('encoded_image.txt', 'w') as encoded_file:
                encoded_file.write(encoded_image)
            
            # Return a redirect to the next page
            return redirect(url_for('next_page'))
        
        return 'No image file provided', 400
    
    return 'Only POST requests are allowed', 405
# Use the secure_filename function to prevent directory traversal attacks
from werkzeug.utils import secure_filename

def upload_file():
    if request.method == 'POST':
        file = request.files.get('file')
        if file:
            filename = secure_filename(file.filename)
            file.save(filename)
            return 'File uploaded successfully', 200
        
        return 'No file provided', 400
    
    return 'Only POST requests are allowed', 405
# Use the getsizeof function to prevent denial of service attacks
import os

def upload_large_file():
    if request.method == 'POST':
        file = request.files.get('file')
        if file:
            # Check if the file is too large
            if file.content_length > 10 * 1024 * 1024:  # 10MB
                return 'File too large', 413
            
            # Save the file to disk
            filename = secure_filename(file.filename)
            file.save(filename)
            return 'File uploaded successfully', 200
        
        return 'No file provided', 400
    
    return 'Only POST requests are allowed', 405
# Use the md5 library to prevent file tampering attacks
import hashlib

def upload_file_with_check():
    if request.method == 'POST':
        file = request.files.get('file')
        if file:
            # Check the file hash to prevent tampering
            hash = hashlib.md5(file.read()).hexdigest()
            with open('expected_hash.txt', 'r') as hash_file:
                expected_hash = hash_file.read()
            if hash != expected_hash:
                return 'File tampered with', 400
            
            # Save the file to disk
            filename = secure_filename(file.filename)
            file.save(filename)
            return 'File uploaded successfully', 200
        
        return 'No file provided', 400
    
    return 'Only POST requests are allowed', 405
# Use the secure_filename function to prevent directory traversal attacks
from werkzeug.utils import secure_filename

def upload_file_with_check():
    if request.method == 'POST':
        file = request.files.get('file')
        if file:
            filename = secure_filename(file.filename)
            file.save(filename)
            
            # Check if the file is an image
            if not file.content_type.startswith('image/'):
                return 'Only images are allowed', 400
            
            # Check the file hash to prevent tampering
            hash = hashlib.md5(file.read()).hexdigest()
            with open('expected_hash.txt', 'r') as hash_file:
                expected_hash = hash_file.read()
            if hash != expected_hash:
                return 'File tampered with', 400
            
            return 'File uploaded successfully', 200
        
        return 'No file provided', 400
    
    return 'Only POST requests are allowed', 405
