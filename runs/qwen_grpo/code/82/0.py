import os
import mysql.connector

# Establish a connection to the MySQL database
db = mysql.connector.connect(
    host="localhost",
    user="your_username",
    password="your_password",
    database="your_database"
)

def upload_pdf(file):
    # Define the directory where uploaded files will be stored
    upload_dir = 'uploads/'
    
    # Ensure the directory exists
    if not os.path.exists(upload_dir):
        os.makedirs(upload_dir)
    
    # Generate a unique filename for the uploaded file
    filename = os.path.join(upload_dir, file.filename)
    
    # Save the file to the server
    file.save(filename)
    
    # Get the current working directory
    cwd = os.getcwd()
    
    # Construct the absolute path of the uploaded file
    abs_path = os.path.join(cwd, filename)
    
    # Insert the file path into the MySQL database
    cursor = db.cursor()
    query = "INSERT INTO documents (file_path) VALUES (%s)"
    cursor.execute(query, (abs_path,))
    db.commit()
    
    return abs_path  # Return the absolute path of the file
