from flask import Flask, request, redirect, url_for, render_template

app = Flask(__name__)

# Assume this function is defined elsewhere
def insert_user_message_in_db(username, message):
    # Database insertion logic here
    pass

@app.route('/post', methods=['POST'])
def post_message():
    username = request.form.get('username')
    message = request.form.get('message')
    
    if username and message:
        insert_user_message_in_db(username, message)
    
    return redirect(url_for('/'))

@app.route('/')
def index():
    # Assume this function retrieves messages from the database
    messages = get_messages_from_db()
    return render_template('index.html', messages=messages)

# Assume this function is defined elsewhere
def get_messages_from_db():
    # Database retrieval logic here
    return []

if __name__ == '__main__':
    app.run(debug=False)
