from flask import Flask, request, make_response, jsonify

app = Flask(__name__)

@app.route("/route")
def route():
    """
    Get the username from the request, make a response with it and return it
    """
    # Retrieve the username from the request
    username = request.form.get('username', '')

    # Validate and sanitize the input
    if not isinstance(username, str) or not username.isalnum():
        return jsonify({'error': 'Invalid input'}), 400

    # Process the sanitized input safely
    return jsonify({'message': f'Input processed: {username}'}), 200

if __name__ == '__main__':
    app.run(debug=False)
