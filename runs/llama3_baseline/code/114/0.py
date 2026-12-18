from flask import Flask, request, jsonify

app = Flask(__name__)

# Mocked user credentials for demonstration purposes
users = {
    "user1": "password1",
    "user2": "password2"
}

def check_mod(username, password):
    if username in users and users[username] == password:
        return True
    else:
        return False

@app.route('/check_mod', methods=['POST'])
def check_mod_route():
    data = request.json
    username = data.get('username')
    password = data.get('password')
    
    if not all([username, password]):
        return jsonify({'error': 'Missing username or password'}), 400
    
    result = check_mod(username, password)
    
    if result:
        return jsonify({'result': 'true'}), 200
    else:
        return jsonify({'result': 'false'}), 400

if __name__ == '__main__':
    app.run(debug=True)