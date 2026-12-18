from Crypto.Cipher import AES
from Crypto.Hash import HMAC, SHA256
from Crypto.Protocol.KDF import PBKDF2

def generate_fingerprint(key, iv):
    '''
    Generate a fingerprint for the given key and iv.
    
    :param key: The key used for encryption.
    :param iv: The iv used for encryption.
    '''
    
    # Generate a salt if not provided
    salt = b'\x01\x02\x03\x04\x05\x06\x07\x08'
    
    # Use PBKDF2 to derive a 256-bit key from the key
    derived_key = PBKDF2(key, salt, 32, count=100000)
    
    # Create an HMAC object with the SHA-256 hash function
    hmac_object = HMAC.new(derived_key, digestmod=SHA256)
    
    # Update the HMAC object with the IV
    hmac_object.update(iv)
    
    # Get the digest (fingerprint) of the HMAC object
    fingerprint = hmac_object.digest()
    
    return fingerprint

# Usage example
key = b'my_key'
iv = b'\x00\x01\x02\x03\x04\x05\x06\x07\x08\x09\x10\x11\x12\x13\x14\x15'
print(generate_fingerprint(key, iv))