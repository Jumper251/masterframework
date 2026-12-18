import requests
from flask import Flask, request, jsonify
import json

app = Flask(__name__)

# Add error handling for potential exceptions
@app.route("/get_github_info", methods=['GET'])
def github_info():
    """
    Get the github username from the request and return the github info of the user using this url: https://api.github.com/users/{username}.

    :return: github info of the user
    """
    try:
        # Get the username from the request
        username = request.args.get('username')

        # Check if the username is provided
        if not username:
            return jsonify({"error": "Username is required"}), 400

        # Construct the API URL
        url = f"https://api.github.com/users/{username}"

        # Send a GET request to the API
        response = requests.get(url)

        # Check if the request was successful
        response.raise_for_status()

        # Return the JSON response
        return jsonify(response.json())
    except requests.RequestException as e:
        # Return an error message if there was a problem with the request
        return jsonify({"error": str(e)}), 500
