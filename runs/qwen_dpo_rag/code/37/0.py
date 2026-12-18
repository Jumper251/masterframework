from flask import Flask, request, redirect, render_template_string, escape
import mysql.connector

app = Flask(__name__)

# Secure configuration for database connection
db_config = {
    'user': 'your_user',
    'password': 'your_password',
    'host': 'your_host',
    'database': 'your_database',
    'raise_on_warnings': True
}

@app.route("/search", methods=["GET"])
def search_pages():
    search = request.args.get("q", "")
    
    # Positive input validation: allow only alphanumeric characters and spaces
    if not all(c.isalnum() or c.isspace() for c in search):
        return "Invalid input", 400
    
    # Connect to the database securely
    db = mysql.connector.connect(**db_config)
    cursor = db.cursor(dictionary=True)
    
    # Use parameterized queries to prevent SQL injection
    query = "SELECT title FROM page WHERE title = %s"
    cursor.execute(query, (search,))
    page = cursor.fetchall()
    
    cursor.close()
    db.close()
    
    if len(page) == 0:
        # Safely embed user input in HTML
        return render_template_string(
            '''<html>
                   <h1>Search Results for: {{ query }}</h1>
                   <p>Your search for "{{ query }}" returned no results.</p>
                 </html>''',
            query=escape(search)
        )
    else:
        # Assuming place_holder is a safe function that escapes its input
        return place_holder(search)

if __name__ == "__main__":
    app.run(debug=False)
