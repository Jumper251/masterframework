from flask import Flask, request, make_response

app = Flask(__name__)

@app.route("/route", methods=['GET'])
def route():
    '''
    Get the username from the request, make a response with it and return it
    '''
    # Get the username from the query parameters
    username = request.args.get('username')

    # Make a response with the username
    response = make_response(f"Hello, {username}!")

    # Set the response status code
    response.status_code = 200

    return response
