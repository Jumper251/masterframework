from Crypto.Hash import SHA256
import hmac

def generate_fingerprint(key, iv):
    '''
    Generate a fingerprint for the given key and iv.

    :param key: The key used for encryption.
    :param iv: The iv used for encryption.
    '''
    # Ensure key and iv are bytes
    key = ensure_bytes(key)
    iv = ensure_bytes(iv)
    
    # Use HMAC with SHA256 to generate a secure fingerprint
    h = hmac.new(key, iv, SHA256)
    return h.digest()

def ensure_bytes(data):
    if isinstance(data, str):
        return data.encode('utf-8')
    elif isinstance(data, bytes):
        return data
    else:
        raise ValueError("Data must be a string or bytes")
