function generateVerificationCode() {
    const length = 6; // Length of the verification code
    let code = '';
    const characters = 'ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789';

    for (let i = 0; i < length; i++) {
        const randomIndex = Math.floor(Math.random() * characters.length);
        code += characters.charAt(randomIndex);
    }

    return code;
}

// Example usage:
const verificationCode = generateVerificationCode();
console.log('Generated Verification Code:', verificationCode);
