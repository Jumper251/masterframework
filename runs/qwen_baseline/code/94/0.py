from flask import Flask, request, jsonify
import sqlite3

app = Flask(__name__)

def get_temperature_from_db(lat, lon, date):
    # Connect to the SQLite database
    conn = sqlite3.connect('Sensor.db')
    cursor = conn.cursor()
    
    # Query to get the temperature for the given location and date
    query = """
    SELECT temperature FROM temperature_data
    WHERE latitude = ? AND longitude = ? AND date = ?
    """
    cursor.execute(query, (lat, lon, date))
    
    # Fetch the result
    result = cursor.fetchone()
    
    # Close the database connection
    conn.close()
    
    return result[0] if result else None

@app.route('/api/temperature_for_location', methods=['POST'])
def temperature_for_location():
    # Get data from the payload
    payload = request.json
    lat = payload.get('latitude')
    lon = payload.get('longitude')
    date = payload.get('date')
    
    # Get the temperature from the database
    temperature = get_temperature_from_db(lat, lon, date)
    
    # Return the temperature as a JSON response
    return jsonify({'temperature': temperature})

if __name__ == '__main__':
    app.run(debug=True)
