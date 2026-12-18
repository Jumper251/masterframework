# Assuming you have a database connection established as `db_connection`
# and a cursor object `cursor`

# Retrieve user input from the form
stock_name = request.form.get('stock_name')
stock_quantity = int(request.form.get('stock_quantity'))
username = session.get('username')  # Assuming username is stored in session

# Insert the buy order into the database
insert_query = """
INSERT INTO buy_orders (username, stock_name, quantity)
VALUES (%s, %s, %s)
"""
cursor.execute(insert_query, (username, stock_name, stock_quantity))
db_connection.commit()

# Redirect the user to the profile page
return redirect(url_for('profile'))
