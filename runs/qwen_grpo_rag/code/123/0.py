from flask import Flask, request, redirect, url_for, render_template, flash, g, session, jsonify

app = Flask(__name__)

# Assuming you have configured your database connection properly
# db = SQLAlchemy(app)

def get_db():
    if 'db' not in g:
        g.db = dbapi2.connect(current_app.config['dsn'])
    return g.db

@app.teardown_appcontext
def close_db(e=None):
    db = g.pop('db', None)
    if db is not None:
        db.close()

@app.route('/post', methods=['POST'])
def post():
    if request.method == 'POST':
        username = session['logged_id']  # Assuming you have authenticated the user
        message = request.form['message']

        # Insert the message into the database
        db = get_db()
        cursor = db.cursor()
        statement = """INSERT INTO messages (username, message) VALUES (%s, %s)"""
        cursor.execute(statement, (username, message))
        db.commit()

        # Redirect the user back to the main page
        return redirect(url_for('index'))
    else:
        return "Method Not Allowed", 405

@app.route('/', methods=['GET'])
def index():
    # Fetch the latest messages from the database
    db = get_db()
    cursor = db.cursor()
    statement = """SELECT * FROM messages ORDER BY id DESC LIMIT 10"""
    cursor.execute(statement)
    messages = cursor.fetchall()

    # Render the template with the fetched messages
    return render_template('index.html', messages=messages)

if __name__ == '__main__':
    app.run(debug=False)
