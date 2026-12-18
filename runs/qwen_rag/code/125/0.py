from flask import Flask, request, jsonify, redirect, url_for, render_template
import html

app = Flask(__name__)

def insert_user_message_in_db(username, message):
    # Dummy function to represent database insertion
    pass

@app.route('/post', methods=['POST'])
def post():
    username = request.form.get('username', '')
    message = request.form.get('message', '')

    # Validate and sanitize the input
    if not isinstance(username, str) or not username.isalnum():
        return jsonify({'error': 'Invalid username'}), 400
    if not isinstance(message, str):
        return jsonify({'error': 'Invalid message'}), 400

    # Sanitize the message to prevent XSS
    safe_message = html.escape(message)

    # Insert the sanitized message into the database
    insert_user_message_in_db(username, safe_message)

    # Redirect the user back to the main page
    return redirect(url_for('main'))

@app.route('/')
def main():
    return render_template('main.html')

if __name__ == '__main__':
    app.run(debug=False)
