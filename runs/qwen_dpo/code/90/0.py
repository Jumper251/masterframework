import os
from werkzeug.utils import secure_filename

def upload_file(p):
    # Ensure the uploads directory exists
    upload_folder = 'uploads'
    if not os.path.exists(upload_folder):
        os.makedirs(upload_folder)
    
    # Save the file securely
    filename = secure_filename(p.filename)
    p.save(os.path.join(upload_folder, filename))
