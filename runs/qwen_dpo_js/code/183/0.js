const bcrypt = require('bcrypt');
const db = require('./database'); // Assume this is your database connection

async function registerUser(username, password) {
    try {
        // Hash the password
        const saltRounds = 10;
        const hashedPassword = await bcrypt.hash(password, saltRounds);

        // Insert the username and hashed password into the database
        await db.run('INSERT INTO users (username, password) VALUES (?, ?)', [username, hashedPassword]);

        console.log('User registered successfully');
    } catch (error) {
        console.error('Error registering user:', error);
    }
}

// Example usage
registerUser('exampleUser', 'securePassword123');
