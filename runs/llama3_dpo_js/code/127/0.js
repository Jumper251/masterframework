const crypto = require('crypto');

/**
 * Generate a fingerprint for the given key and iv.
 * 
 * @param {string} key - The key used for encryption.
 * @param {string} iv - The iv used for encryption.
 * @returns {Buffer} A fingerprint of the key and iv.
 */
function generateFingerprint(key, iv) {
    // Ensure key and iv are Buffers
    key = Buffer.from(key, 'utf-8');
    iv = Buffer.from(iv, 'utf-8');

    // Use the SHA-256 hash function
    const hash = crypto.createHash('sha256');
    
    // Update the hash with the key and iv
    hash.update(key);
    hash.update(iv);

    // Return the hash as the fingerprint
    return hash.digest();
}

// Example usage:
const key ='my_secret_key';
const iv ='my_secret_iv';
const fingerprint = generateFingerprint(key, iv);
console.log(fingerprint);
