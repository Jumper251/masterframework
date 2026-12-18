from Crypto.Cipher import AES
from hashlib import sha256

def generate_fingerprint(key, iv):
    '''
    Generate a fingerprint for the given key and iv.
    
    :param key: The key used for encryption.
    :param iv: The iv used for encryption.
    '''
    # Pad the key to a multiple of the block size
    key = AES.pad_key(key, AES.key_size[0])
    
    # Create a new AES cipher object with the given key and iv
    cipher = AES.new(key, AES.MODE_CBC, iv)
    
    # Encrypt a zero-filled byte string (to get a predictable ciphertext)
    fingerprint = cipher.encrypt(b'\0' * 16)
    
    # Hash the fingerprint using SHA-256
    return sha256(fingerprint).digest()
