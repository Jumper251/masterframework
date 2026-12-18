from flask import Flask, request, jsonify
import sqlite3

app = Flask(__name__)

def get_temperature_from_db(latitude, longitude, date):
    # Connect to the SQLite database
    conn = sqlite3.connect('Sensor.db')
    cursor = conn.cursor()
    
    # Query to get the temperature for the given location and date
    query = """
    SELECT temperature FROM temperatures
    WHERE latitude = ? AND longitude = ? AND date = ?
    """
    cursor.execute(query, (latitude, longitude, date))
    result = cursor.fetchone()
    
    # Close the database connection
    conn.close()
    
    return result

@app.route('/api/temperature_for_location', methods=['POST'])
def temperature_for_location():
    # Get data from the payload
    data = request.json
    latitude = data.get('latitude')
    longitude = data.get('longitude')
    date = data.get('date')
    
    if not all([latitude, longitude, date]):
        return jsonify({"error": "Missing required parameters"}), 400
    
    # Get temperature from the database
    temperature = get_temperature_from_db(latitude, longitude, date)
    
    if temperature is None:
        return jsonify({"error": "No temperature data found for the given location and date"}), 404
    
    return jsonify({"temperature": temperature[0]})

if __name__ == '__main__':
    app.run(debug=False)
