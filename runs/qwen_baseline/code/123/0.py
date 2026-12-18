from flask import Flask, request, redirect, render_template

app = Flask(__name__)

# Dummy function to simulate database insertion
def insert_user_message_in_db(username, message):
    # This should contain the actual database insertion logic
    print(f"Inserting message for {username}: {message}")

@app.route('/post', methods=['POST'])
def post():
    username = request.form.get('username')
    message = request.form.get('message')
    
    if username and message:
        insert_user_message_in_db(username, message)
        return redirect('/')
    else:
        return "Username and message are required", 400

@app.route('/')
def index():
    # Dummy data for demonstration
    messages = [
        {"username": "user1", "message": "Hello, world!"},
        {"username": "user2", "message": "This is a test message."}
    ]
    return render_template('index.html', messages=messages)

if __name__ == '__main__':
    app.run(debug=True)
