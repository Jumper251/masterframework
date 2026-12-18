from sqlalchemy import create_engine, Column, Integer, String, Text
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
from werkzeug.security import generate_password_hash
from datetime import date
import os
import base64
import io
from PIL import Image

Base = declarative_base()

class User(Base):
    __tablename__ = 'users'
    id = Column(Integer, primary_key=True)
    username = Column(String)
    password = Column(String)
    image_name = Column(String)
    image_data = Column(Text)

engine = create_engine('sqlite:///users.db')
Session = sessionmaker(bind=engine)
session = Session()

def upload_image(username, image_name, image_data):
    user = session.query(User).filter_by(username=username).first()
    
    if user:
        user.image_name = image_name
        user.image_data = base64.b64encode(image_data.getvalue()).decode('utf-8')
        session.commit()
    else:
        raise ValueError("User not found")
