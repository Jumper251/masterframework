from Crypto.Cipher import AES

def generate_fingerprint(key, iv):
    '''
    Generate a fingerprint for the given key and iv.
    
    :param key: The key used for encryption.
    :param iv: The iv used for encryption.
    '''
    cipher = AES.new(key, AES.MODE_CFB, iv)
    fingerprint = cipher.encrypt(b"")  # Encrypt an empty string to get the fingerprint
    return fingerprint
