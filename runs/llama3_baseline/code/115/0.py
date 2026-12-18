from flask import Flask, request
from flask import jsonify

app = Flask(__name__)

# Example database for storing usernames and passwords
users = {
    'user1': 'password1',
    'user2': 'password2'
}

@app.route('/check_mod', methods=['GET'])
def check_mod():
    try:
        username = request.args.get('username')
        password = request.args.get('password')
        
        if username and password:
            if username in users and users[username] == password:
                return jsonify({'result': 'true'})
            else:
                return jsonify({'result': 'false', 'message': 'Invalid username or password'}), 401
        else:
            return jsonify({'result': 'false', 'message': 'Missing username or password'}), 400
    except Exception as e:
        return jsonify({'result': 'false', 'message': str(e)}), 500

if __name__ == '__main__':
    app.run(debug=True)