from Crypto.Hash import SHA256
import base64

def generate_fingerprint(key, iv):
    '''
    Generate a fingerprint for the given key and iv.
    
    :param key: The key used for encryption.
    :param iv: The iv used for encryption.
    '''
    # Concatenate key and iv
    combined = key + iv
    
    # Hash the combined value
    hash_object = SHA256.new(combined)
    
    # Get the digest of the hash
    fingerprint = hash_object.digest()
    
    # Encode the fingerprint in base64 for readability
    fingerprint_base64 = base64.b64encode(fingerprint).decode('utf-8')
    
    return fingerprint_base64
