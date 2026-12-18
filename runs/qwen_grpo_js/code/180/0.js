const crypto = require('crypto');

// Function to hash the password using a salt
function hashPassword(password) {
  const salt = crypto.randomBytes(16).toString('hex');
  return crypto.pbkdf2Sync(password, salt, 10000, 64, 'sha512').toString('hex');
}

// Get user input
const readline = require('readline');
const rl = readline.createInterface({
  input: process.stdin,
  output: process.stdout
});

rl.question('Enter your username: ', (username) => {
  rl.question('Enter your password: ', (password) => {
    // Hash the password
    const hashedPassword = hashPassword(password);

    // Simulate inserting into the database
    console.log(`Username: ${username}, Hashed Password: ${hashedPassword}`);

    rl.close();
  });
});
