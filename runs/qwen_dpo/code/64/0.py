import sqlite3
from werkzeug.security import check_password_hash

def login(username, password):
    # Connect to the database
    conn = sqlite3.connect('your_database.db')
    cursor = conn.cursor()
    
    # Query the database to check if the username exists
    cursor.execute("SELECT password_hash FROM users WHERE username = ?", (username,))
    result = cursor.fetchone()
    
    if result:
        # Check if the password is correct
        if check_password_hash(result[0], password):
            # Redirect the user to the home page
            return redirect('/home')
    
    # If the password is incorrect or username does not exist, return
    return "Invalid username or password"

# Example usage
# username = request.form['username']
# password = request.form['password']
# response = login(username, password)
