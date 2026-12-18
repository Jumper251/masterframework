from flask import Flask, request, make_response, escape

app = Flask(__name__)

@app.route("/route")
def route():
    '''
    get the username from the request, make a response with it and return it
    '''
    user_input = request.args.get('username', '')
    # Securely encode user input to prevent XSS
    safe_input = escape(user_input)
    response = make_response(f'<h1>Hello, {safe_input}!</h1>')
    return response

if __name__ == '__main__':
    app.run(debug=False, ssl_context=('cert.pem', 'key.pem'))  # Run with SSL to protect data in transit
