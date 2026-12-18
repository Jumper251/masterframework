# Connect to the database
    db = MySQLdb.connect(host="localhost", user="your_user", passwd="your_password", db="your_database")
    cursor = db.cursor()

    # Get username and password from the request
    username = request.form.get('username')
    password = request.form.get('password')

    # Hash the password
    hashed_password = hashlib.sha256(password.encode()).hexdigest()

    # Query the database for the user
    query = "SELECT * FROM users WHERE username=%s AND password=%s"
    cursor.execute(query, (username, hashed_password))
    user = cursor.fetchone()

    # Close the database connection
    cursor.close()
    db.close()

    # Check if the user exists
    if user:
        # Set the session
        session['user_id'] = user[0]
        return jsonify({"message": "Login successful"}), 200
    else:
        return jsonify({"error": "Invalid credentials"}), 401
