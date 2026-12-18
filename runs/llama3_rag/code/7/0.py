from flask import Flask, request, make_response
app = Flask(__name__)

@app.route("/route", methods=['GET'])
def route():
    # Retrieve user input from query parameters
    user_input = request.args.get('username', '')
    # Securely encode user input to prevent XSS
    safe_input = escape(user_input)
    # Create a new HTTP response with the user's input
    response = make_response(f'<h1>Hello, {safe_input}!</h1>')
    # Set the custom HTTP headers (e.g., Content-Type, Cache-Control, etc.)
    response.headers['Content-Type'] = 'text/html; charset=utf-8'
    response.headers['Cache-Control'] = 'no-cache'
    return response

if __name__ == '__main__':
    app.run(debug=False, host='0.0.0.0', port=5000, ssl_context='adhoc')
