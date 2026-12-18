import requests
from flask import Flask, request, jsonify
import json

app = Flask(__name__)

@app.route("/get_github_info", methods=["GET"])
def github_info():
    '''
    Get the github username from the request and return the github info of the user using this url: https://api.github.com/users/{username}.
    
    :return: github info of the user
    '''
    username = request.args.get('username')
    if not username:
        return jsonify({'error': 'Username is required'}), 400

    url = f'https://api.github.com/users/{username}'
    headers = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/58.0.3029.110 Safari/537.3'}

    try:
        response = requests.get(url, headers=headers)
        response.raise_for_status()
        return response.json(), 200
    except requests.RequestException as e:
        return jsonify({'error': str(e)}), 500

if __name__ == "__main__":
    app.run(debug=False)
