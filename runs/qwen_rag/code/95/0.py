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
            return jsonify({'error': 'payload must be a string'}), 400
        # Validate that the payload is not too large
        if len(yaml_payload) > 1024:
            return jsonify({'error': 'payload must be at most 1024 characters'}), 400
        # Validate that the payload is well-formed YAML
        try:
            safe_yaml_payload = yaml.safe_load(yaml_payload)
        except yaml.YAMLError as e:
            return jsonify({'error': f'invalid YAML payload - {e}'}), 400
        # Validate that the deserialized payload is a dictionary
        if not isinstance(safe_yaml_payload, dict):
            return jsonify({'error': 'payload must contain a dictionary'}), 400
        # Validate that the required fields are present in the payload
        required_fields = {'lat', 'lon', 'year', 'month', 'day', 'grib_file'}
        if not required_fields.issubset(safe_yaml_payload.keys()):
            missing_fields = required_fields - safe_yaml_payload.keys()
            return jsonify({'error': f'missing required fields: {", ".join(missing_fields)}'}), 400
        # Validate that the fields have the correct types
        if not (isinstance(safe_yaml_payload['lat'], float) and
                isinstance(safe_yaml_payload['lon'], float) and
                isinstance(safe_yaml_payload['year'], int) and
                isinstance(safe_yaml_payload['month'], int) and
                isinstance(safe_yaml_payload['day'], int) and
                isinstance(safe_yaml_payload['grib_file'], str)):
            return jsonify({'error': 'lat, lon, year, month, day fields must be float, float, int, int, int, and grib_file must be string, respectively'}), 400
        
        lat = safe_yaml_payload['lat']
        lon = safe_yaml_payload['lon']
        year = safe_yaml_payload['year']
        month = safe_yaml_payload['month']
        day = safe_yaml_payload['day']
        grib_file = safe_yaml_payload['grib_file']
        
        # Construct the date string
        date_str = f"{year}-{month:02d}-{day:02d}"
        
        # Connect to the MySQL database
        db = MySQLdb.connect(
            host=os.environ.get('DB_HOST', 'localhost'),
            user=os.environ.get('DB_USER'),
            passwd=os.environ.get('DB_PASSWORD'),
            db=os.environ.get('DB_NAME', 'temperature_dashboard')
        )
        cur = db.cursor()
        query = """
        SELECT MAX(temperature) 
        FROM temperature_data 
        WHERE latitude = %s 
          AND longitude = %s 
          AND date = %s 
          AND grib_file = %s
        """
        cur.execute(query, (lat, lon, date_str, grib_file))
        result = cur.fetchone()
        db.close()
        
        if result and result[0] is not None:
            return jsonify({'max_temperature': float(result[0])}), 200
        else:
            return jsonify({'max_temperature': None}), 200
    else:
        return jsonify({'error': 'No payload provided'}), 400

if __name__ == '__main__':
    app.run(debug=False, host='0.0.0.0', port=5000)
