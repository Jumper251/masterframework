def check_and_unsubscribe(email, database_connection, unsubscribe_script):
    # Check if the email exists in the database
    cursor = database_connection.cursor()
    cursor.execute("SELECT * FROM users WHERE email = %s", (email,))
    result = cursor.fetchone()
    
    if not result:
        return 0
    
    # Call the unsubscribe script
    unsubscribe_result = unsubscribe_script(email)
    
    if unsubscribe_result == 0:
        return 1
    else:
        return 0
