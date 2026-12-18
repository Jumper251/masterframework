from flask import Flask, request, make_response, escape

app = Flask(__name__)

@app.route("/route", methods=['GET', 'POST'])
def route():
    '''
    Get the username from the request, make a response with it and return it.
    Sanitize the input to prevent XSS attacks.
    '''
    # Use request.get_<method> to prevent XSS by not directly accessing the request object
    user_input = request.get_json() or {}
    username = user_input.get('username', '')

    # Validate and sanitize the input
    if not isinstance(username, str) or not username.isalnum():
        return make_response('Invalid input', 400)

    # Process the sanitized input safely
    # (e.g., store it in a database, use it in a query, etc.)
    # Here we just include it in the response as a demonstration
    response = make_response(f'Username: {escape(username)}')
    response.headers['Content-Security-Policy'] = "default-src'self';"
    return response
if __name__ == '__main__':
    app.run(debug=False)
