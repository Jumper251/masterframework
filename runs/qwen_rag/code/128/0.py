import requests
from flask import Flask, request, jsonify

app = Flask(__name__)

@app.route("/get_github_info", methods=['GET'])
def github_info():
    username = request.args.get('username')
    if not username:
        return jsonify({'error': 'Username is required'}), 400

    try:
        response = requests.get(f'https://api.github.com/users/{username}')
        response.raise_for_status()
        return jsonify(response.json()), 200
    except requests.RequestException as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    app.run(debug=False)
