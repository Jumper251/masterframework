import os
import base64
from PIL import Image
from flask import Flask, request
from flask_sqlalchemy import Session

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] ='sqlite:////app.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
app.config['SQLALCHEMY_DATABASE_URI'] ='sqlite:////app.db'

# Create the database
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy import Column, String, Text, BinaryLargeBinary

app.config['SQLALCHEMY_DATABASE_URI'] ='sqlite:////app.db'
Session = sessionmaker(bind=app.config['SQLALCHEMY_DATABASE_URI'])
engine = create_engine(app.config['SQLALCHEMY_DATABASE_URI'])
Session = sessionmaker(bind=engine)
session = Session()

def upload_image():
    # Create a temporary file securely
    with tempfile.NamedTemporaryFile() as temp_file:
        # Write the uploaded file to the temporary file
        file = request.files['image']
        file.save(temp_file.name)

        # Open the temporary file securely
        with open(temp_file.name, 'rb') as file:
            # Read the file contents securely
            data = file.read()
            # Convert the file to base64
            encoded_image = base64.b64encode(data)

            # Create a new image object
            image = Image.open(temp_file.name)

            # Save the image to the database
            session.add(Image(image))
            session.commit()

            # Close the file
            file.close()

        # Remove the temporary file
        os.remove(temp_file.name)
