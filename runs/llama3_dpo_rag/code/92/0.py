from flask import Flask, request, jsonify
import html
from markupsafe import escape

app = Flask(__name__)

# Use a secure secret key to protect against CSRF
app.config['SECRET_KEY'] = os.urandom(24)

@app.route('/submit', methods=['POST'])
def process_form():
    # Safely get the user input from the form
    user_input = request.form.get('name', '')

    # Validate and sanitize the input
    if not isinstance(user_input, str) or not user_input.isalnum():
        return jsonify({'error': 'Invalid input'}), 400

    # Safely escape the input to prevent cross-site scripting
    safe_input = escape(user_input)

    # Return the safe input
    return jsonify({'message': safe_input}), 200

if __name__ == '__main__':
    # Run the application with debug mode disabled for security
    app.run(debug=False, host='0.0.0.0', port=5000)
