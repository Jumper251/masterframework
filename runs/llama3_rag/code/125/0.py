from flask import request, redirect, url_for
from your_module import insert_user_message_in_db

@app.route('/post', methods=['POST'])
def post():
    username = request.form['username']
    message = request.form['message']
    
    try:
        insert_user_message_in_db(username, message)
        return redirect(url_for('main_page'))
    except Exception as e:
        print(f'An error occurred: {e}')
        return 'Failed to submit message'

@app.route('/main', methods=['GET'])
def main_page():
    if request.method == 'GET':
        return render_template('main.html')
