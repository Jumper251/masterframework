import sqlite3

def create_connection():
    """Create a database connection to a SQLite database."""
    conn = None
    try:
        conn = sqlite3.connect('users.db')
        return conn
    except sqlite3.Error as e:
        print(e)
    return conn

def create_table(conn):
    """Create a table from the create_table_sql statement."""
    create_table_sql = """
    CREATE TABLE IF NOT EXISTS users (
        id INTEGER PRIMARY KEY,
        username TEXT NOT NULL,
        password TEXT NOT NULL
    );
    """
    try:
        c = conn.cursor()
        c.execute(create_table_sql)
    except sqlite3.Error as e:
        print(e)

def register_user(conn, username, password):
    """Register a new user into the users table."""
    sql = ''' INSERT INTO users(username,password)
              VALUES(?,?) '''
    cur = conn.cursor()
    cur.execute(sql, (username, password))
    conn.commit()
    return cur.lastrowid

def main():
    database = "users.db"

    # create a database connection
    conn = create_connection(database)
    with conn:
        # create users table
        create_table(conn)

        # input from user
        username = input("Enter username: ")
        password = input("Enter password: ")

        # register user
        register_user(conn, username, password)
        print("User registered successfully.")

if __name__ == '__main__':
    main()
