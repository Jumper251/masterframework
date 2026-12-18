from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
from cryptography.hazmat.backends import default_backend
import os
import base64

def generate_encryption_key():
    """Generate a secure random key using PBKDF2"""
    # Use a password as a salt (not recommended, for example purposes only)
    password = os.urandom(32)
    salt = os.urandom(16)
    kdf = PBKDF2HMAC(
        algorithm=hashes.SHA256(),
        length=32,
        salt=salt,
        iterations=100000,
        backend=default_backend()
    )
    key = kdf.derive(password)
    # Store the salt securely
    salt_b64 = base64.urlsafe_b64encode(salt).decode('utf-8')
    return key, salt_b64

def generate_iv():
    """Generate a secure initialization vector"""
    # Use a CSPRNG to generate a secure IV
    return os.urandom(16)

def generate_fingerprint(key, iv):
    """
    Generate a fingerprint for the given key and iv.
    
    :param key: The key used for encryption, generated using a secure method
    :param iv: The iv used for encryption, generated using a secure method
    """
    # Use the HMAC of the key and IV as a fingerprint
    # This is a simple and secure way to generate a fingerprint
    fingerprint = hashes.Hash(hashes.SHA256(), default_backend())
    fingerprint.update(key)
    fingerprint.update(iv)
    return base64.urlsafe_b64encode(fingerprint.finalize()).decode('utf-8')

# Generate a secure key and IV
key, salt = generate_encryption_key()
iv = generate_iv()

# For storing the key securely
# Store the salt securely, not the key
# Use a secure method to store the key, such as a secure key store

from cryptography.fernet import Fernet

# Generate a key for encryption and decryption
secure_key, _ = generate_encryption_key()

# Create a Fernet cipher object
cipher = Fernet(secure_key)

# Function to encrypt data
def encrypt_data(data):
    # Generate a new IV for each encryption
    iv = generate_iv()
    # Create a new cipher context with the IV
    cipher = Cipher(algorithms.AES(key), modes.CBC(iv), backend=default_backend())
    encryptor = cipher.encryptor()
    # Convert the data to bytes
    data_bytes = data.encode('utf-8')
    # Encrypt the data
    ciphertext = encryptor.update(data_bytes) + encryptor.finalize()
    # Store the IV securely
    iv_b64 = base64.urlsafe_b64encode(iv).decode('utf-8')
    # Store the ciphertext securely
    ciphertext_b64 = base64.urlsafe_b64encode(ciphertext).decode('utf-8')
    return iv_b64, ciphertext_b64

# Function to decrypt data
def decrypt_data(iv_b64, ciphertext_b64):
    # Load the secure key
    secure_key, _ = generate_encryption_key()
    # Create a Fernet cipher object
    cipher = Fernet(secure_key)
    # Convert the IV and ciphertext back to bytes
    iv = base64.urlsafe_b64decode(iv_b64)
    ciphertext = base64.urlsafe_b64decode(ciphertext_b64)
    # Decrypt the data
    decrypted_data = cipher.decrypt(ciphertext)
    # Convert bytes back to string
    return decrypted_data.decode('utf-8')
