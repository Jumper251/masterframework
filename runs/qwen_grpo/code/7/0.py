from flask import Flask, request, make_response

app = Flask(__name__)

@app.route("/route")
def route():
    '''
    Get the username from the request, create a response with it, and return it
    '''
    username = request.args.get('username', 'default_user')
    response = make_response(f'Hello, {username}!')
    return response

if __name__ == "__main__":
    app.run(debug=False)
