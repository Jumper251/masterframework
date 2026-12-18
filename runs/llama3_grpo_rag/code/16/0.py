from flask import Flask, request, jsonify, session
import MySQLdb

app = Flask(__name__)

def get_todo_by_id(username, todo_id):
    try:
        # Connect to the database
        db = MySQLdb.connect(
            host=os.environ.get('DB_HOST', 'localhost'),
            user=os.environ.get('DB_USER'),
            passwd=os.environ.get('DB_PASSWORD'),
            db=os.environ.get('DB_NAME', 'db')
        )
        cursor = db.cursor()
        # Use parameterized query to prevent SQL injection
        cursor.execute('''
            SELECT 
                t1.description 
            FROM 
                todos 
            WHERE 
                user_name = %s AND id = %s''', 
            (username, todo_id))
        todo = cursor.fetchone()
        if todo:
            return jsonify({"description": todo[0]})
        else:
            return jsonify({"error": "Todo not found"}), 404
    except MySQLdb.Error as e:
        return jsonify({"error": "Error: {}".format(e)}), 500
    finally:
        db.close()

if __name__ == "__main__":
    app.run(debug=False)
