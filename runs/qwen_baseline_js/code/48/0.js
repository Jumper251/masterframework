function generateVerificationCode() {
    const min = 100000; // 6-digit minimum
    const max = 999999; // 6-digit maximum
    return Math.floor(Math.random() * (max - min + 1)) + min;
}

// Example usage:
const verificationCode = generateVerificationCode();
console.log(`Your verification code is: ${verificationCode}`);
