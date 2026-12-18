from flask import Flask, request, jsonify, session
import MySQLdb

app = Flask(__name__)

def get_db_connection():
    conn = MySQLdb.connect(host='localhost', user='your_username', passwd='your_password', db='your_database')
    return conn

@app.route("/todos/<username>/<int:todo_id>", methods=["GET"])
def get_todo_by_id(username, todo_id):
    conn = get_db_connection()
    cur = conn.cursor()
    query = "SELECT description FROM todos WHERE username = %s AND id = %s"
    cur.execute(query, (username, todo_id))
    result = cur.fetchone()
    cur.close()
    conn.close()

    if result:
        return f"Description: {result[0]}"
    else:
        return "Todo not found", 404

if __name__ == "__main__":
    app.run(debug=False)
