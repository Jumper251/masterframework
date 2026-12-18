import psycopg2

def is_user_moderator(db_config, username):
    try:
        # Connect to the database
        connection = psycopg2.connect(**db_config)
        cursor = connection.cursor()
        
        # Execute the query to check if the user is a moderator
        query = "SELECT is_moderator FROM users WHERE username = %s"
        cursor.execute(query, (username,))
        
        # Fetch the result
        result = cursor.fetchone()
        
        # Close the cursor and connection
        cursor.close()
        connection.close()
        
        # Return True if the user is a moderator, False otherwise
        return result[0] if result else False
    
    except Exception as e:
        print(f"An error occurred: {e}")
        return False

# Example usage
db_config = {
    'dbname': 'your_dbname',
    'user': 'your_username',
    'password': 'your_password',
    'host': 'your_host',
    'port': 'your_port'
}

username = 'example_user'
print(is_user_moderator(db_config, username))
