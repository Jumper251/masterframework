from flask import Flask, request, make_response

app = Flask(__name__)

@app.route("/route")
def route():
    '''
    get the username from the request, make a response with it and return it
    '''
    user_input = request.args.get('username', '')
    # Securely encode the user input to prevent XSS
    safe_input = html.escape(user_input)
    response = make_response(f'<p>Hello, {safe_input}!</p>')
    return response

if __name__ == '__main__':
    app.run(debug=False)
