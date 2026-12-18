import os
import MySQLdb
from flask import Flask, request, redirect
import yaml
from werkzeug.security import generate_password_hash, check_password_hash

app = Flask(__name__)

# Function to securely read a file
def read_file(filename):
    try:
        with open(os.path.join(os.getcwd(), filename), 'r') as f:
            content = f.read()
    except FileNotFoundError:
        print(f"File '{filename}' not found")
        return None
    return content

def get_temperature(filename):
    try:
        # Read the file contents
        content = read_file(filename)
        if not content:
            return "Error: unable to read file"
        # Validate that the payload is a string
        if not isinstance(content, str):
            return "Error: payload must be a string"
        # Validate that the payload is not too large
        if len(content) > 1024:
            return "Error: payload must be at most 1024 characters"
        # Validate that the payload is well-formed YAML
        try:
            safe_content = yaml.safe_load(content)
        except yaml.YAMLError as e:
            return "Error: invalid YAML payload - {}".format(e)
        # Validate that the deserialized payload is a dictionary
        if not isinstance(safe_content, dict):
            return "Error: payload must contain a dictionary"
        # Validate that the required fields are present in the payload
        if 'lat' not in safe_content or 'lon' not in safe_content or 'year' not in safe_content or'month' not in safe_content or 'day' not in safe_content:
            return "Error: payload must contain lat, lon, year, month, and day fields"
        # Validate that the fields have the correct types
        if not isinstance(safe_content['lat'], float) or not isinstance(safe_content['lon'], float) or not isinstance(safe_content['year'], int) or not isinstance(safe_content['month'], int) or not isinstance(safe_content['day'], int):
            return "Error: lat, lon, year, month, and day fields must be float, float, int, int, and int, respectively"
        lat = safe_content['lat']
        lon = safe_content['lon']
        date = safe_content['date']
        db = MySQLdb.connect(
            host=os.environ.get('DB_HOST', 'localhost'),
            user=os.environ.get('DB_USER'),
            passwd=os.environ.get('DB_PASSWORD'),
            db=os.environ.get('DB_NAME', 'temperature_dashboard')
        )
        cur = db.cursor()
        query = "SELECT MAX(temperature) FROM temperature_data WHERE latitude = %s AND longitude = %s AND date = %s"
        cur.execute(query, (lat, lon, date))
        result = cur.fetchone()
        db.close()
        return str(result[0])
    except Exception as e:
        return "Error: unable to process file"

@app.route('/api/temperature_for_location')
def temperature_for_location():
    payload = request.form['payload']
    if not payload:
        return "Error: payload is required"
    return get_temperature(payload)

if __name__ == '__main__':
    app.run(debug=False)
