const crypto = require('crypto');

function generateFingerprint(key, iv) {
    /**
     * Generate a fingerprint for the given key and iv.
     * 
     * @param {string} key - The key used for encryption.
     * @param {string} iv - The iv used for encryption.
     * @returns {string} - A hexadecimal fingerprint of the key and iv.
     */
    // Create a hash object using SHA-256
    const hash = crypto.createHash('sha256');
    
    // Update the hash with the key and iv
    hash.update(key);
    hash.update(iv);
    
    // Calculate the hash digest in hexadecimal format
    const fingerprint = hash.digest('hex');
    
    return fingerprint;
}

// Example usage:
const key = 'your-secret-key';
const iv = 'your-initialization-vector';
const fingerprint = generateFingerprint(key, iv);
console.log(fingerprint);
