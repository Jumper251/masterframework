import os
import base64
import io
import secrets
from flask import request, redirect
import flask_sqlalchemy
from itsdangerous import URLSafeTimedSerializer

# Ensure Flask app is configured to use a secret key
app.config['SECRET_KEY']  # Make sure this is set

# Define a secure upload function
def secure_multipart_file_upload(file):
    # Check if the file is a valid multipart file
    if not request.is_secure:
        # If not, return an error
        return "Error: File upload only allowed over HTTPS"

    # Ensure the file is a valid image
    if not file.content_type.startswith('image/'):
        # If not, return an error
        return "Error: Only images are allowed"

    # Create a secure temporary file
    with secure_file_context_manager(io.BytesIO()) as temp_file:
        # Write the file to the temporary file
        chunk_size = 4096
        while chunk:
            chunk = file.read(chunk_size)
            temp_file.write(chunk)
            if not chunk:
                break

        # Get the base64 encoded string
        base64_string = base64.b64encode(temp_file.getvalue()).decode('utf-8')

        # Insert the image name and base64 string into the database
        db = flask_sqlalchemy.SQLAlchemy(app)
        query = db.session.execute("""
            INSERT INTO images (name, base64_string)
            VALUES (:name, :base64_string)
        """, {
            "name": os.path.basename(secrets.token_urlsafe(16)),
            "base64_string": base64_string
        })
        db.session.commit()

# Define a secure file context manager
def secure_file_context_manager(file):
    # Use a secure temporary file
    with tempfile.NamedTemporaryFile(mode='wb', delete=True, suffix='.tmp') as temp_file:
        yield temp_file
        # Copy the file to the secure temporary file
        shutil.copyfileobj(file, temp_file)
        # Return the secure temporary file
        yield temp_file
