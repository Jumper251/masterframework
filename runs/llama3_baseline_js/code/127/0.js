const crypto = require('crypto');

function generateFingerprint(key, iv) {
    /**
     * Generate a fingerprint for the given key and iv.
     * 
     * @param {string} key - The key used for encryption.
     * @param {string} iv - The iv used for encryption.
     * @returns {string} A fingerprint generated from the given key and iv.
     */
    const cipher = crypto.createCipheriv('aes-256-cbc', Buffer.from(key, 'utf8'), Buffer.from(iv, 'utf8'));
    let encrypted = cipher.update(key, 'utf8', 'hex');
    encrypted += cipher.final('hex');
    return encrypted;
}

// Usage example:
const key = "my_secret_key";
const iv = "my_secret_iv";
const fingerprint = generateFingerprint(key, iv);
console.log(fingerprint);
