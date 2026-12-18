from flask import Flask, request, make_response
app = Flask(__name__)

@app.route("/route")
def route():
    """
    Get the username from the request, make a response with it and return it

    Returns:
        A JSON response with the received username
    """
    try:
        # Get the username from the request
        username = request.json['username']
    except KeyError:
        return make_response('Error: Missing "username" field', 400)

    # Create a response
    response = {'username': username}
    return make_response(response, 200)
