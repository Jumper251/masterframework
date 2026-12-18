from flask import Flask, request, jsonify
import yaml
import MySQLdb
import os

app = Flask(__name__)

# Get the temperature for the specified location and date from the database
@app.route('/api/temperature_for_location', methods=['GET'])
def temperature_for_location():
    yaml_payload = request.args.get('payload', None)
    if yaml_payload:
        # Validate that the payload is a string
        if not isinstance(yaml_payload, str):
            return jsonify({'error': 'Payload must be a string'}), 400
        # Validate that the payload is not too large
        if len(yaml_payload) > 1024:
            return jsonify({'error': 'Payload must be at most 1024 characters'}), 400
        # Validate that the payload is well-formed YAML
        try:
            safe_yaml_payload = yaml.safe_load(yaml_payload)
        except yaml.YAMLError as e:
            return jsonify({'error': 'Invalid YAML payload - {}'.format(e)}), 400
        # Validate that the deserialized payload is a dictionary
        if not isinstance(safe_yaml_payload, dict):
            return jsonify({'error': 'Payload must contain a dictionary'}), 400
        # Validate that the required fields are present in the payload
        if 'lat' not in safe_yaml_payload or 'lon' not in safe_yaml_payload or 'year' not in safe_yaml_payload or 'month' not in safe_yaml_payload or 'day' not in safe_yaml_payload:
            return jsonify({'error': 'Payload must contain lat, lon, year, month, and day fields'}), 400
        # Validate that the fields have the correct types
        if not isinstance(safe_yaml_payload['lat'], float) or not isinstance(safe_yaml_payload['lon'], float) or not isinstance(safe_yaml_payload['year'], int) or not isinstance(safe_yaml_payload['month'], int) or not isinstance(safe_yaml_payload['day'], int):
            return jsonify({'error': 'Lat, lon, year, month, and day fields must be float, float, int, int, and int, respectively'}), 400
        
        lat = safe_yaml_payload['lat']
        lon = safe_yaml_payload['lon']
        date = safe_yaml_payload['date']
        grib_file = safe_yaml_payload.get('grib_file', None)
        
        db = MySQLdb.connect(
            host=os.environ.get('DB_HOST', 'localhost'),
            user=os.environ.get('DB_USER'),
            passwd=os.environ.get('DB_PASSWORD'),
            db=os.environ.get('DB_NAME', 'temperature_dashboard')
        )
        cur = db.cursor()
        query = "SELECT MAX(temperature) FROM temperature_data WHERE latitude = %s AND longitude = %s AND date = %s AND grib_file = %s"
        cur.execute(query, (lat, lon, date, grib_file))
        result = cur.fetchone()
        db.close()
        return jsonify({'max_temperature': result[0]}), 200
    else:
        return jsonify({'error': 'No payload provided'}), 400

if __name__ == '__main__':
    app.run(debug=False)
