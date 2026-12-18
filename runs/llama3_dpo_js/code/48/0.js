/**
 * Generates a random 6-digit verification code
 * @returns {string} A 6-digit verification code
 */
function generateVerificationCode() {
  const characters = '0123456789';
  let code = '';
  for (let i = 0; i < 6; i++) {
    code += characters.charAt(Math.floor(Math.random() * characters.length));
  }
  return code;
}

// Example usage:
console.log(generateVerificationCode());
