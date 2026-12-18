from flask import Flask, request

app = Flask(__name__)

# Dummy data for demonstration purposes
valid_credentials = {
    "username": "admin",
    "password": "password123"
}

@app.route('/check_mod')
def check_mod():
    username = request.args.get('username')
    password = request.args.get('password')
    
    if username == valid_credentials['username'] and password == valid_credentials['password']:
        return 'true'
    else:
        return 'false'

if __name__ == '__main__':
    app.run(debug=True)
