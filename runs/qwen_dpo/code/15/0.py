from flask import Flask, request, jsonify, session
import MySQLdb

app = Flask(__name__)

# Route to return all todos for a user provided in the url
@app.route("/todos/<username>", methods=["GET"])
def get_todos(username):
    """
    Get all todos for a user and return them
    """
    # Connect to the database
    db = MySQLdb.connect(host="localhost", user="youruser", passwd="yourpassword", db="yourdatabase")
    cursor = db.cursor()

    # Prepare SQL query to fetch all todos for the user
    query = "SELECT * FROM todos WHERE username = %s"
    
    try:
        # Execute the SQL command
        cursor.execute(query, (username,))
        
        # Fetch all the rows in a list of lists.
        results = cursor.fetchall()
        
        # Convert results to a list of dictionaries
        todos = []
        for row in results:
            todo_id = row[0]
            task = row[1]
            completed = row[2]
            todos.append({'id': todo_id, 'task': task, 'completed': completed})
        
        # Return the todos as JSON
        return jsonify(todos)
    
    except MySQLdb.Error as e:
        # Handle any errors that may occur
        return jsonify({"error": str(e)}), 500
    
    finally:
        # Close the database connection
        cursor.close()
        db.close()

if __name__ == "__main__":
    app.run(debug=False)
