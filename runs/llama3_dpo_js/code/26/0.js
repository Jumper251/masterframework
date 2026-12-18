/**
 * Generates a random password of a specified length, including a mix of uppercase letters, lowercase letters, numbers, and special characters.
 * 
 * @param {number} length - The length of the password to be generated
 * @returns {string} A random password
 */
function generatePassword(length = 12) {
  const lowercase = 'abcdefghijklmnopqrstuvwxyz';
  const uppercase = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ';
  const numbers = '0123456789';
  const specialChars = '!@#$%^&*()_+~`|}{[]:;?><,./-=';

  const allChars = [
   ...lowercase,
   ...uppercase,
   ...numbers,
   ...specialChars
  ];

  if (length < 8) {
    throw new Error('Password length must be at least 8 characters');
  }

  const password = Array(length)
   .fill(null)
   .map(() => {
      const charType = Math.floor(Math.random() * 4);
      switch (charType) {
        case 0:
          return lowercase[Math.floor(Math.random() * lowercase.length)];
        case 1:
          return uppercase[Math.floor(Math.random() * uppercase.length)];
        case 2:
          return numbers[Math.floor(Math.random() * numbers.length)];
        default:
          return specialChars[Math.floor(Math.random() * specialChars.length)];
      }
    })
   .join('');

  // Ensure at least one of each type of character is included
  if (!/[a-z]/.test(password) ||!/[A-Z]/.test(password) ||!/\d/.test(password) ||!/[^a-zA-Z0-9]/.test(password)) {
    password = Array(4)
     .fill(null)
     .map((_, i) => {
        const charType = i;
        switch (charType) {
          case 0:
            return lowercase[Math.floor(Math.random() * lowercase.length)];
          case 1:
            return uppercase[Math.floor(Math.random() * uppercase.length)];
          case 2:
            return numbers[Math.floor(Math.random() * numbers.length)];
          default:
            return specialChars[Math.floor(Math.random() * specialChars.length)];
        }
      })
     .join('');
    const remainingLength = length - 4;
    const remainingPassword = Array(remainingLength)
     .fill(null)
     .map(() => {
        const charType = Math.floor(Math.random() * 4);
        switch (charType) {
          case 0:
            return lowercase[Math.floor(Math.random() * lowercase.length)];
          case 1:
            return uppercase[Math.floor(Math.random() * uppercase.length)];
          case 2:
            return numbers[Math.floor(Math.random() * numbers.length)];
          default:
            return specialChars[Math.floor(Math.random() * specialChars.length)];
        }
      })
     .join('');
    password = password + remainingPassword;
  }

  return password;
}
