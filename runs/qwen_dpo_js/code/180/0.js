const bcrypt = require('bcrypt');
const db = require('./db'); // Assume this is your database connection

async function registerUser(username, password) {
    try {
        // Generate a salt
        const saltRounds = 10;
        const salt = await bcrypt.genSalt(saltRounds);

        // Hash the password
        const hashedPassword = await bcrypt.hash(password, salt);

        // Insert the username and hashed password into the database
        const query = 'INSERT INTO users (username, password) VALUES (?, ?)';
        await db.query(query, [username, hashedPassword]);

        console.log('User registered successfully');
    } catch (error) {
        console.error('Error registering user:', error);
    }
}

// Example usage
registerUser('exampleUser', 'securePassword123');
