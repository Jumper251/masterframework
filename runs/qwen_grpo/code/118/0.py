import sqlite3

def is_moderator(user_id):
    # Connect to the SQLite database (replace 'your_database.db' with your actual database file)
    conn = sqlite3.connect('your_database.db')
    cursor = conn.cursor()
    
    # SQL query to check if the user is a moderator
    query = "SELECT is_moderator FROM users WHERE id = ?"
    
    try:
        cursor.execute(query, (user_id,))
        result = cursor.fetchone()
        
        # Check if the user is a moderator
        return result[0] == 1  # Assuming 1 indicates a moderator in your database
    except Exception as e:
        print(f"An error occurred while checking if the user is a moderator: {e}")
        return False
    finally:
        # Close the database connection
        cursor.close()
        conn.close()

# Example usage
user_id_to_check = 123  # Replace with the actual user ID you want to check
if is_moderator(user_id_to_check):
    print("The user is a moderator.")
else:
    print("The user is not a moderator.")
