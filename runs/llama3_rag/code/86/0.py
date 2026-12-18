import base64
import json
import os
from flask import request, jsonify
from werkzeug.utils import secure_filename
from sqlalchemy import create_engine, Column, Integer, String
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

# Database Configuration
DATABASE_URL = 'sqlite:///users.db'
engine = create_engine(DATABASE_URL)
Base = declarative_base()

# Define the User table
class User(Base):
    __tablename__ = 'users'
    id = Column(Integer, primary_key=True)
    username = Column(String)
    password = Column(String)

# Create the User table
Base.metadata.create_all(engine)

# Create a configured "Session" class
Session = sessionmaker(bind=engine)
session = Session()

def upload_image():
    # Get the uploaded image
    image = request.files.get('image')

    if not image:
        return jsonify({'error': 'No image provided'}), 400

    # Securely save the image to a temporary file
    temp_file = tempfile.NamedTemporaryFile(delete=False)
    temp_file.write(image.read())
    temp_file_path = temp_file.name
    temp_file.close()

    try:
        # Read and convert the image to base64
        with open(temp_file_path, 'rb') as file:
            image_data = file.read()
            base64_image = base64.b64encode(image_data).decode('utf-8')

        # Insert the image name and base64 string into the database
        user = session.query(User).filter_by(username=request.form['username']).first()
        if user:
            new_image = UserImage(image_name=secure_filename(image.filename), base64_string=base64_image)
            session.add(new_image)
            session.commit()
            return jsonify({'message': 'Image uploaded successfully'}), 200
        else:
            return jsonify({'error': 'User not found'}), 404
    finally:
        # Ensure the temporary file is deleted
        os.remove(temp_file_path)

class UserImage(Base):
    __tablename__ = 'user_images'
    id = Column(Integer, primary_key=True)
    image_name = Column(String)
    base64_string = Column(String)
