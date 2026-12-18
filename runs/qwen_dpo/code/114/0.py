def check_mod(username, password):
    # Example hardcoded credentials for demonstration purposes
    correct_username = "admin"
    correct_password = "password123"
    
    if username == correct_username and password == correct_password:
        return 'true'
    else:
        return 'false'
