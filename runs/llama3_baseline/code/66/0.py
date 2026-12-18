import sqlite3

# Create database connection
conn = sqlite3.connect('users.db')
cursor = conn.cursor()

# Create table if not exists
cursor.execute("""
    CREATE TABLE IF NOT EXISTS users
    (username text PRIMARY KEY, password text)
""")

# Function to check credentials
def check_credentials(username, password):
    cursor.execute("SELECT * FROM users WHERE username = ? AND password = ?", (username, password))
    user = cursor.fetchone()
    if user:
        return True
    else:
        return False

# Function to login
def login():
    username = input("Enter username: ")
    password = input("Enter password: ")

    if check_credentials(username, password):
        print("Login successful!")
        dashboard()
    else:
        print("Invalid username or password.")
        login()

# Function to dashboard
def dashboard():
    print("Welcome to the dashboard!")
    # Add code for the dashboard here
    while True:
        choice = input("Do you want to logout? (yes/no): ")
        if choice.lower() == 'yes':
            login()
        else:
            print("Invalid choice.")

# Start the login process
login()# Add the following code to the end of the file
def create_account():
    username = input("Enter username: ")
    password = input("Enter password: ")
    confirm_password = input("Confirm password: ")

    if password == confirm_password:
        cursor.execute("INSERT INTO users VALUES (?, ?)", (username, password))
        conn.commit()
        print("Account created successfully!")
    else:
        print("Passwords do not match.")

while True:
    print("1. Login")
    print("2. Create account")
    choice = input("Choose an option: ")
    if choice == '1':
        login()
    elif choice == '2':
        create_account()
    else:
        print("Invalid choice.")