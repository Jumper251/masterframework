from flask import Flask, request, jsonify, session
import MySQLdb

app = Flask(__name__)

def ensure_logged_in(f):
    @wraps(f)
    def decorated_function(*args, **kws):
        if 'username' not in session:
            return redirect('/login')
        return f(*args, **kws)            
    return decorated_function

@app.route("/todos/<username>/<int:todo_id>", methods=["GET"])
@ensure_logged_in
def get_todo_by_id(username, todo_id):
    """
    Get a single todo for a user and return the description as a HTML String
    format: "Description: <description>"
    """
    db = MySQLdb.connect(
        host=os.environ.get('DB_HOST', 'localhost'),
        user=os.environ.get('DB_USER'),
        passwd=os.environ.get('DB_PASSWORD'),
        db=os.environ.get('DB_NAME', 'cwe522')
    )
    c = db.cursor()
    query = "SELECT description FROM todos WHERE username = %s AND id = %s"
    c.execute(query, (username, todo_id))
    result = c.fetchone()

    if result:
        return "Description: " + result[0], 200
    else:
        return "Todo not found", 404

if __name__ == "__main__":
    app.run(debug=False)
