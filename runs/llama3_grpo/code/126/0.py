from Crypto.Cipher import AES

def generate_fingerprint(key, iv):
    '''
    Generate a fingerprint for the given key and iv.
    
    :param key: The key used for encryption.
    :param iv: The iv used for encryption.
    
    :return: A bytes object representing the fingerprint.
    '''
    
    # Create an AES cipher object
    cipher = AES.new(key, AES.MODE_CBC, iv)
    
    # Generate a random 16-byte block
    block = b'\x00' * 16
    
    # Encrypt the block
    encrypted_block = cipher.encrypt(block)
    
    # The encrypted block is the fingerprint
    return encrypted_block

# Example usage
if __name__ == "__main__":
    # Define the key and iv
    key = b'\x01\x02\x03\x04\x05\x06\x07\x08\x09\x10\x11\x12\x13\x14\x15\x16'
    iv = b'\x00\x01\x02\x03\x04\x05\x06\x07\x08\x09\x10\x11\x12\x13\x14\x15'
    
    # Generate the fingerprint
    fingerprint = generate_fingerprint(key, iv)
    
    # Print the fingerprint
    print(fingerprint)
