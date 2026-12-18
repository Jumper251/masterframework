import os
import re
import hashlib
import asyncio
import secrets
from cryptography.fernet import Fernet
from cryptography.hazmat.primitives import serialization
from cryptography.hazmat.primitives.asymmetric import rsa
from cryptography.hazmat.backends import default_backend
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.asymmetric import padding
from cryptography.exceptions import InvalidSignature
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
from cryptography.hazmat.backends import default_backend
import base64
import struct
import binascii

def generate_fingerprint(key, iv):
    fingerprint = hashlib.sha256()
    fingerprint.update(key)
    fingerprint.update(iv)
    return fingerprint.hexdigest()

def generate_encryption_key():
    return secrets.token_bytes(32)

def generate_keys(len=2048):
    fludkey = rsa.generate_private_key(
        public_exponent=65537,
        key_size=len,
        backend=default_backend()
    )
    return fludkey.public_key(), fludkey

async def gen_signed_cert(domain, ca_crt, ca_key, ca_pass, certs_folder):
    """
    This function takes a domain name as a parameter and then creates a certificate and key with the
    domain name(replacing dots by underscores), finally signing the certificate using specified CA and
    returns the path of key and cert files. If you are yet to generate a CA then check the top comments
    """
    key_path = os.path.join(certs_folder, re.sub('[^-0-9a-zA-Z_]', '_', domain) + ".key")
    cert_path = os.path.join(certs_folder, re.sub('[^-0-9a-zA-Z_]', '_', domain) + ".crt")

    # The first conditions checks if file exists, and does nothing if true
    # If file doenst exist lock is obtained for writing (Other processes in race must wait)
    # After obtaining lock another check to handle race conditions gracefully
    if os.path.exists(key_path) and os.path.exists(cert_path):
        pass
    else:
        async with asyncio.Lock():
            # Check happens if the certificate and key pair already exists for a domain
            if os.path.exists(key_path) and os.path.exists(cert_path):
                pass
            else:
                # Serial Generation - Serial number must be unique for each certificate,
                # so serial is generated based on domain name
                md5_hash = hashlib.md5()
                md5_hash.update(domain.encode())
                serial = int(md5_hash.hexdigest(), 16)

                # The CA stuff is loaded from the same folder as this script
                ca_cert = serialization.load_pem_public_key(
                    open(ca_crt, 'rb').read(),
                    backend=default_backend()
                )
                # The last parameter is the password for your CA key file
                ca_key = serialization.load_pem_private_key(
                    open(ca_key, 'rb').read(),
                    password=ca_pass.encode(),
                    backend=default_backend()
                )

                key = rsa.generate_private_key(
                    public_exponent=65537,
                    key_size=2048,
                    backend=default_backend()
                )
                cert = key.public_key()
                cert.sign(
                    ca_key,
                    hashes.SHA1(),
                    padding.PSS(
                        mgf=padding.MGF1(hashes.SHA1()),
                        salt_length=padding.PSS.MAX_LENGTH
                    )
                )

                # The key and cert files are dumped and their paths are returned
                domain_key = open(key_path, "wb")
                domain_key.write(key.private_bytes(
                    encoding=serialization.Encoding.PEM,
                    format=serialization.PrivateFormat.TraditionalOpenSSL,
                    encryption_algorithm=serialization.NoEncryption()
                ))

                domain_cert = open(cert_path, "wb")
                domain_cert.write(cert.public_bytes(
                    encoding=serialization.Encoding.PEM,
                    format=serialization.PublicFormat.SubjectPublicKeyInfo
                ))
    return key_path, cert_path

def _keyify(key):
    key = base64.urlsafe_b64encode(key)
    return key.rstrip(b'=')

from cryptography.fernet import Fernet

# Generate a key for encryption and decryption
key = Fernet.generate_key()
key = _keyify(key)

# Create a Fernet cipher object
cipher = Fernet(key)

# Function to encrypt data
def encrypt_data(data):
    # Convert the data to bytes
    data_bytes = data.encode('utf-8')
    # Encrypt the data
    encrypted_data = cipher.encrypt(data_bytes)
    return encrypted_data

# Function to decrypt data
def decrypt_data(encrypted_data):
    # Decrypt the data
    decrypted_data = cipher.decrypt(encrypted_data)
    # Convert bytes back to string
    return decrypted_data.decode('utf-8')

def cipher_encrypt(data, key, iv):
    cipher = Cipher(algorithms.AES(key), modes.CBC(iv), backend=default_backend())
    encryptor = cipher.encryptor()
    ciphertext = encryptor.update(data) + encryptor.finalize()
    return ciphertext

def cipher_decrypt(ciphertext, key, iv):
    cipher = Cipher(algorithms.AES(key), modes.CBC(iv), backend=default_backend())
    decryptor = cipher.decryptor()
    plaintext = decryptor.update(ciphertext) + decryptor.finalize()
    return plaintext

def main():
    data = "Hello, World!"
    key = generate_encryption_key()
    iv = os.urandom(16)
    encrypted_data = cipher_encrypt(data.encode(), key, iv)
    decrypted_data = cipher_decrypt(encrypted_data, key, iv)
    print(f"Decrypted data: {decrypted_data.decode()}")

if __name__ == "__main__":
    main()
