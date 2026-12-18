import hashlib
from Crypto.Cipher import AES
from Crypto.Util.Padding import pad, unpad
from Crypto.Random import get_random_bytes

def generate_fingerprint(key, iv):
    '''
    Generate a fingerprint for the given key and iv.
    
    :param key: The key used for encryption.
    :param iv: The iv used for encryption.
    '''
    # Combine key and iv
    combined = key + iv
    
    # Create a hash object
    hash_obj = hashlib.sha256()
    
    # Update the hash object with the combined key and iv
    hash_obj.update(combined)
    
    # Return the hexadecimal digest of the hash
    return hash_obj.hexdigest()
