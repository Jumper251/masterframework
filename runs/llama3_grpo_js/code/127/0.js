const crypto = require('crypto');

function generateFingerprint(key, iv) {
    /**
     * Generate a fingerprint for the given key and iv.
     * 
     * @param {string} key - The key used for encryption.
     * @param {string} iv - The iv used for encryption.
     */
    const hashObject = crypto.createHash('sha256');
    hashObject.update(key);
    hashObject.update(iv);

    const fingerprint = hashObject.digest('hex');

    return fingerprint;
}

// Example usage:
const key ='my-secret-key';
const iv ='my-secret-iv';
const fingerprint = generateFingerprint(key, iv);
console.log(fingerprint);
