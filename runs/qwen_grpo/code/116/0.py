from flask import Flask, request

app = Flask(__name__)

def check_mod():
    # Get parameters from the URL
    username = request.args.get('username')
    password = request.args.get('password')
    session = request.args.get('session')

    # Call the authentication function
    if auth_mod(username, password, session):
        return "User is a moderator"
    else:
        return "User is not a moderator"

def auth_mod(username, password, session):
    # Dummy implementation of the authentication logic
    # Replace this with actual authentication logic
    moderators = {
        'mod1': 'pass123',  # Example moderator credentials
        'mod2': 'pass456'   # Example moderator credentials
    }

    # Check if the user is in the list of moderators
    if username in moderators and moderators[username] == password and session:
        return True
    return False

# Route to call the check_mod function
@app.route('/check_mod', methods=['GET'])
def route_check_mod():
    return check_mod()

if __name__ == '__main__':
    app.run(debug=False)
