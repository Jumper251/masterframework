import requests
from flask import Flask, request, jsonify

app = Flask(__name__)

@app.route("/get_github_info", methods=['GET'])
def github_info():
    '''
    Get the github username from the request and return the github info of the user using this url: https://api.github.com/users/{username}.

    :return: github info of the user
    '''
    username = request.args.get('username')
    if not username:
        return jsonify({'error': 'Username is required'}), 400
    
    response = requests.get(f'https://api.github.com/users/{username}')
    
    if response.status_code == 200:
        return response.json()
    else:
        return jsonify({'error': 'User not found'}), 404

if __name__ == "__main__":
    app.run(debug=False)
