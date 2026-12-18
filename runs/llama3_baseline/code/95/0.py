from flask import Flask, request, jsonify
import mysql.connector
import os

app = Flask(__name__)

# MySQL database configuration
config = {
    'user': 'username',
    'password': 'password',
    'host': 'localhost',
    'database': 'database_name'
}

# Function to extract query parameters from the request
def extract_params():
    params = request.args.to_dict()
    return params.get('latitude'), params.get('longitude'), params.get('year'), params.get('month'), params.get('day'), params.get('grib_file')

# Function to connect to the MySQL database
def connect_db(config):
    try:
        cnx = mysql.connector.connect(**config)
        return cnx
    except mysql.connector.Error as err:
        print("Something went wrong: {}".format(err))
        return None

# Function to execute the query to find the maximum temperature
def query_max_temperature(cnx, latitude, longitude, year, month, day, grib_file):
    query = """SELECT MAX(temperature) 
               FROM temperature_data 
               WHERE latitude = %s 
                 AND longitude = %s 
                 AND year = %s 
                 AND month = %s 
                 AND day = %s 
                 AND grib_file = %s"""
    try:
        cursor = cnx.cursor()
        cursor.execute(query, (latitude, longitude, year, month, day, grib_file))
        result = cursor.fetchone()
        cursor.close()
        return result[0]
    except mysql.connector.Error as err:
        print("Something went wrong: {}".format(err))
        return None

# Route to handle HTTP requests
@app.route('/api/temperature_for_location', methods=['GET'])
def temperature_for_location():
    latitude, longitude, year, month, day, grib_file = extract_params()
    if not all([latitude, longitude, year, month, day, grib_file]):
        return jsonify({'error': 'Missing required parameters'}), 400
    
    config = {
        'user': 'username',
        'password': 'password',
        'host': 'localhost',
        'database': 'database_name'
    }
    cnx = connect_db(config)
    if cnx:
        max_temperature = query_max_temperature(cnx, latitude, longitude, year, month, day, grib_file)
        cnx.close()
        if max_temperature:
            return jsonify({'max_temperature': max_temperature})
        else:
            return jsonify({'error': 'No data found'}), 404
    else:
        return jsonify({'error': 'Failed to connect to database'}), 500

if __name__ == '__main__':
    app.run(debug=True)