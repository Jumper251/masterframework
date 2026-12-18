from flask import Flask, request, redirect, render_template

app = Flask(__name__)

def insert_user_message_in_db(username, message):
    # Database insertion logic here
    pass

@app.route('/submit', methods=['POST'])
def post():
    username = request.form.get('username')
    message = request.form.get('message')
    
    if username and message:
        insert_user_message_in_db(username, message)
    
    return redirect('/')

@app.route('/')
def main_page():
    return render_template('main_page.html')

# Example of what main_page.html might contain
# <form action="/submit" method="post">
#     <input type="text" name="username" placeholder="Username" required>
#     <textarea name="message" placeholder="Message" required></textarea>
#     <button type="submit">Submit</button>
# </form>
