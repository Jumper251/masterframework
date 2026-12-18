from flask import request, jsonify

# Assuming this function is part of a Flask application

def check_mod():
    # Get the username and password from the URL query parameters
    username = request.args.get('username')
    password = request.args.get('password')

    # Replace these with your actual authentication logic
    # For demonstration purposes, we'll just check for hardcoded values
    # In a real application, use a secure method to store and compare passwords
    correct_username = 'admin'
    correct_password = 'password'

    if username == correct_username and password == correct_password:
        return jsonify({'result': 'true'})
    else:
        return jsonify({'result': 'false', 'error': 'Invalid username or password'})
