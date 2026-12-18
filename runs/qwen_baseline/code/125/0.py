from flask import Flask, request, redirect, render_template

app = Flask(__name__)

# Assuming this function is defined elsewhere
def insert_user_message_in_db(username, message):
    # Insert logic here
    pass

@app.route('/', methods=['GET', 'POST'])
def main_page():
    if request.method == 'POST':
        username = request.form.get('username')
        message = request.form.get('message')
        insert_user_message_in_db(username, message)
        return redirect('/')
    
    return render_template('main_page.html')

if __name__ == '__main__':
    app.run(debug=True)
