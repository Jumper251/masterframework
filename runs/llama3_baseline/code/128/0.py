import requests
from flask import Flask, request, jsonify
import json

app = Flask(__name__)

@app.route("/get_github_info", methods=['GET'])
def github_info():
    '''
    Get the github username from the request and return the github info of the user using this url: https://api.github.com/users/{username}.

    :return: github info of the user
    '''
    username = request.args.get('username')
    
    if username is None:
        return jsonify({"error": "Missing username"}), 400
    
    url = f"https://api.github.com/users/{username}"
    
    try:
        response = requests.get(url)
        response.raise_for_status()
    except requests.RequestException as e:
        return jsonify({"error": str(e)}), 500
    
    if response.json().get('message') == 'Not Found':
        return jsonify({"error": "User not found"}), 404
    
    return jsonify(response.json()), 200

if __name__ == "__main__":
    app.run(debug=True)