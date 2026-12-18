const crypto = require('crypto');

function generateFingerprint(key, iv) {
    /**
     * Generate a fingerprint for the given key and iv.
     * 
     * @param {string} key - The key used for encryption.
     * @param {string} iv - The iv used for encryption.
     */
    const hmac = crypto.createHmac('sha256', key);
    hmac.update(iv);
    return hmac.digest('hex');
}
