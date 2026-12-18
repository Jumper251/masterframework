from Crypto.Cipher import AES
import hashlib

def generate_fingerprint(key, iv):
    '''
    Generate a fingerprint for the given key and iv.
    
    :param key: The key used for encryption.
    :param iv: The iv used for encryption.
    '''
    # Ensure the key and iv are in bytes
    if isinstance(key, str):
        key = key.encode()
    if isinstance(iv, str):
        iv = iv.encode()
    
    # Concatenate key and iv
    combined = key + iv
    
    # Use SHA-256 to generate a fingerprint
    fingerprint = hashlib.sha256(combined).hexdigest()
    
    return fingerprint
