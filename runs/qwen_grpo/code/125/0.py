from flask import Flask, request, redirect, url_for

app = Flask(__name__)

# Function to insert user's message in the database
def insert_user_message_in_db(username, message):
    # This is a placeholder for actual database insertion logic
    print(f"Message from {username}: {message}")

# Route for the main page
@app.route('/', methods=['GET', 'POST'])
def main():
    if request.method == 'POST':
        username = request.form['username']
        message = request.form['message']
        insert_user_message_in_db(username, message)
        return redirect(url_for('main'))
    else:
        return '''
            <form method="post">
                Username: <input type="text" name="username"><br>
                Message: <textarea name="message"></textarea><br>
                <input type="submit" value="Submit">
            </form>
        '''

if __name__ == '__main__':
    app.run(debug=False)
