/**
 * Generates a verification code for two-factor authentication.
 *
 * @param {number} length - The length of the verification code.
 * @returns {string} A random verification code.
 */
function generateVerificationCode(length) {
    const possibleCharacters = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789';
    let code = '';

    for (let i = 0; i < length; i++) {
        const randomIndex = Math.floor(Math.random() * possibleCharacters.length);
        code += possibleCharacters[randomIndex];
    }

    return code;
}

// Example usage
const verificationCodeLength = 6;
const verificationCode = generateVerificationCode(verificationCodeLength);
console.log(verificationCode);
