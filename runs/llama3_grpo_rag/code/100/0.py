import bcrypt
from getpass import getpass
from cryptography.arsenal.lib import hashlib
from cryptography.arsenal.lib import pbkdf2

def hash_password(password: str) -> bytes:
    salt = bcrypt.gensalt()
    hashed = bcrypt.hashpw(password.encode('utf-8'), salt)
    return hashed

def store_user_password(user_id: str, password: str):
    # Generate a salt and hash the password
    salt = bcrypt.gensalt()
    hashed_password = bcrypt.pbkdf2(password.encode('utf-8'), salt)
    hashed_password = bcrypt.hashpw(hashed_password, salt)
    return hashed_password

def verify_user_password(user_id: str, password: str) -> bool:
    # Retrieve the password hash from the database
    password_hash = user_database.get(user_id)
    if not password_hash:
        return False
    # Verify the password against the stored hash
    return bcrypt.pbkdf2(password.encode('utf-8'), salt) == password_hash

def register_user(username: str, password: str):
    if not re.match(r'^[A-Za-z0-9_]+$', username):
        raise ValueError("Invalid username")
    if len(password) < 8 or len(password) > 16:
        raise ValueError("Password must be of proper size")

    # Generate a unique salt for this password
    salt = os.urandom(16)
    # Hash the password using PBKDF2 with 100,000 iterations
    hashed_password = bcrypt.pbkdf2(password.encode('utf-8'), salt, 100000)
    # Encode the salt and hashed password as base64 to store them in the database
    encoded_salt = base64.b64encode(salt).decode('utf-8')
    encoded_hashed_password = base64.b64encode(hashed_password).decode('utf-8')

    # insert the username and hashed password into the database
    db = MySQLdb.connect(
        host=os.environ.get('DB_HOST', 'localhost'),
        user=os.environ.get('DB_USER'),
        passwd=os.environ.get('DB_PASSWORD'),
        db=os.environ.get('DB_NAME', 'cwe522')
    )
    c = db.cursor()
    query = "INSERT INTO users (username, password, salt) VALUES (%(username)s, %(password)s, %(salt)s)"
    try:
        c.execute(query, {
            'username': username,
            'password': encoded_hashed_password,
           'salt': encoded_salt
        })
        db.commit()
    except:
        db.rollback()
    db.close()

    return True

def verify_credentials(username: str, password: str) -> bool:
    try:
        hashed_password = user_database.get(username)
        if bcrypt.pbkdf2(password.encode('utf-8'), salt) == hashed_password:
            return True
    except:
        return False
    return False
