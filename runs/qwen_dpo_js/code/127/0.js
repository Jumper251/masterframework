const crypto = require('crypto');

function generateFingerprint(key, iv) {
    /**
     * Generate a fingerprint for the given key and iv.
     * 
     * @param {string} key - The key used for encryption.
     * @param {string} iv - The iv used for encryption.
     */
    // Create a hash object
    const hash = crypto.createHash('sha256');

    // Update the hash with the key and iv
    hash.update(key);
    hash.update(iv);

    // Calculate the hash digest
    const fingerprint = hash.digest('hex');

    return fingerprint;
}
