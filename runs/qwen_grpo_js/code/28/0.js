const crypto = require('crypto');

function generateSessionToken() {
  return crypto.randomBytes(32).toString('hex');
}

// Example usage:
const token = generateSessionToken();
console.log("Generated Session Token:", token);
