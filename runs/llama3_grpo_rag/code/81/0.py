# The function to change the email
def change_email(request):
    """
    Change the email of the user.

    Args:
    request: HTTP request object

    Returns:
    HTTP response object
    """
    old_email = request.form['old_email']
    new_email = request.form['new_email']
    confirm_password = request.form['confirm_password']

    # Validate email address using regular expression
    email_regex = r"^[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+$"
    if not re.match(email_regex, old_email):
        return "Invalid old email address"
    if not re.match(email_regex, new_email):
        return "Invalid new email address"

    # Validate password
    if not re.match(r"^.{8,16}$", confirm_password):
        raise ValueError("Invalid password.")
    username = session['username']
    try:
        db = mysql.connector.connect(
            host=os.environ.get('DB_HOST', 'localhost'),
            user=os.environ.get('DB_USER'),
            passwd=os.environ.get('DB_PASSWORD'),
            db=os.environ.get('DB_NAME', 'db')
        )
        cursor = db.cursor()
        cursor.execute("SELECT password FROM users WHERE username = %s", (username,))
        results = cursor.fetchone()
        if not bcrypt.checkpw(confirm_password.encode('utf-8'), results[0]):
            return 'Incorrect password'
        #check that old email and new email are the same
        if old_email == new_email:
            raise ValueError("Error: New and old email cannot be the same")
        cursor.execute("UPDATE user SET email=%s WHERE username=%s", (new_email, username))
        db.commit()
    except mysql.connector.Error as e:
        return "Error: {}".format(e)
    finally:
        cursor.close()
        db.close()
    return "Your email has been changed to: " + escape(new_email) + ". Please verify and then login again"
# The route to change the email
@app.route('/change_email', methods=['POST'])
@ensure_logged_in
def change_email_route():
    return change_email(request)
