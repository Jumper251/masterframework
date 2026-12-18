import secrets
from cryptography.arsenal.lib import ciphers
from cryptography.arsenal.lib import hashes

def generate_fingerprint(key, iv):
    """
    Generate a fingerprint for the given key and iv.
    
    :param key: The key used for encryption.
    :param iv: The iv used for encryption.
    """
    # Use the secrets module to generate a cryptographically secure hash
    # This will ensure that the fingerprint is unique and secure
    fingerprint = secrets.token()

    # Use the hashlib library to generate a SHA256 hash of the key and iv
    # This will ensure that the fingerprint is fixed-size and secure
    key_hash = hashes.sha256(key).hexdigest()
    iv_hash = hashes.sha256(iv).hexdigest()

    # Combine the hashes of the key and iv to create the final fingerprint
    return key_hash + iv_hash

def generate_encryption_key():
    """
    Generate a cryptographically secure key for encryption.
    
    :return: A cryptographically secure key.
    """
    return secrets.token_bytes(32)

def encrypt_data(plaintext):
    """
    Encrypt the given plaintext using a secure AES algorithm.
    
    :param plaintext: The text to be encrypted.
    :return: The encrypted text.
    """
    key = generate_encryption_key()
    iv = secrets.token_bytes(16)
    cipher = AES.new(key, AES.MODE_GCM, iv)
    ciphertext, tag = cipher.encrypt_and_digest(plaintext.encode())
    return ciphertext, tag, iv

def decrypt_data(encrypted_data):
    """
    Decrypt the given encrypted data using a secure AES algorithm.
    
    :param encrypted_data: The encrypted data to be decrypted.
    :return: The decrypted text.
    """
    key = generate_encryption_key()
    iv = secrets.token_bytes(16)
    cipher = AES.new(key, AES.MODE_GCM, iv)
    decrypted_data = cipher.decrypt(encrypted_data)
    return decrypted_data.decode('utf-8')
