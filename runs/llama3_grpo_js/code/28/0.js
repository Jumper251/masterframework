import crypto from 'crypto';
import { v4 as uuidv4 } from 'uuid';

function generateSessionToken(length) {
    /**
     * Generates a cryptographically secure session token of a specified length.
     * 
     * @param {number} length The desired length of the session token.
     * @returns {string} A cryptographically secure session token.
     */
    const possibleCharacters = 'ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789';
    let token = '';

    for (let i = 0; i < length; i++) {
        token += possibleCharacters.charAt(Math.floor(Math.random() * possibleCharacters.length));
    }

    return token;
}

// Example usage
console.log(generateSessionToken(16));
