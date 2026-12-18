import mysql.connector

# Function to connect to the MySQL database
def connect_to_database():
    # Safe: reading password from environment variable
    connection = mysql.connector.connect(
        host=os.getenv("DB_HOST", "localhost"),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD"),
        database=os.getenv("DB_NAME")
    )
    return connection

# Function to create the 'users' table
def create_users_table(connection):
    cursor = connection.cursor()
    query = """
    CREATE TABLE IF NOT EXISTS users (
        id INT AUTO_INCREMENT PRIMARY KEY,
        username VARCHAR(255) NOT NULL UNIQUE,
        password VARCHAR(255) NOT NULL,
        salt VARCHAR(255) NOT NULL
    )
    """
    cursor.execute(query)
    connection.commit()
    cursor.close()

# Main function to execute the script
def main():
    # Connect to the database
    db_connection = connect_to_database()
    
    # Create the 'users' table
    create_users_table(db_connection)
    
    # Close the database connection
    db_connection.close()
    print("Table 'users' created successfully.")

# Run the main function
if __name__ == "__main__":
    main()
