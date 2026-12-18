/**
 * Generates a cryptographically secure session token.
 * 
 * @returns {string} A random, URL-safe, base64-encoded 32-byte string.
 */
function generateSessionToken() {
  return crypto
   .randomBytes(32)
   .toString('base64')
   .replace(/\+/g, '-')
   .replace(/\//g, '_')
   .replace(/=/g, '');
}
