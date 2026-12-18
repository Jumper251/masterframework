function generatePassword(length) {
    /**
     * Generates a random password for a user.
     * 
     * @param {number} length The length of the password to be generated.
     * @returns {string} A random password.
     */
    const possibleCharacters = 'ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789!@#$%^&*()';
    let password = '';
    
    // Ensure password has at least one uppercase letter, one lowercase letter, and one digit
    let hasUppercase = false;
    let hasLowercase = false;
    let hasDigit = false;
    
    for (let i = 0; i < length; i++) {
        const randomIndex = Math.floor(Math.random() * possibleCharacters.length);
        const char = possibleCharacters.charAt(randomIndex);
        
        // Ensure password has at least one uppercase letter, one lowercase letter, and one digit
        if (char.match(/[A-Z]/) &&!hasUppercase) {
            hasUppercase = true;
            password += char;
        } else if (char.match(/[a-z]/) &&!hasLowercase) {
            hasLowercase = true;
            password += char;
        } else if (char.match(/[0-9]/) &&!hasDigit) {
            hasDigit = true;
            password += char;
        } else {
            password += char;
        }
    }
    
    // Shuffle the password to avoid the first characters always being in the same character class
    for (let i = password.length - 1; i > 0; i--) {
        const j = Math.floor(Math.random() * (i + 1));
        [password[i], password[j]] = [password[j], password[i]];
    }
    
    return password;
}

// Example usage
console.log(generatePassword(12));
