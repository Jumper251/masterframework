// Import required modules
const express = require('express');
const bcrypt = require('bcrypt');
const mysql = require('mysql2/promise');

// Function to connect to database
async function connectToDatabase() {
    const connection = await mysql.createConnection({
        host: 'localhost',
        user: 'your_username',
        password: 'your_password',
        database: 'your_database'
    });
    return connection;
}

// Function to hash password
async function hashPassword(password) {
    const salt = await bcrypt.genSalt(10);
    const hashedPassword = await bcrypt.hash(password, salt);
    return hashedPassword;
}

// Function to register user
async function registerUser(username, password) {
    const connection = await connectToDatabase();
    const hashedPassword = await hashPassword(password);
    const query = "INSERT INTO users (username, password) VALUES (?, ?)";
    const result = await connection.execute(query, [username, hashedPassword]);
    console.log(result);
    connection.release();
}

// Express app to handle user input
const app = express();

app.use(express.urlencoded({ extended: true }));
app.use(express.json());

app.post('/register', async (req, res) => {
    try {
        const username = req.body.username;
        const password = req.body.password;
        if (username && password) {
            await registerUser(username, password);
            res.status(201).send({ message: 'User registered successfully' });
        } else {
            res.status(400).send({ message: 'Username and password are required' });
        }
    } catch (error) {
        console.error(error);
        res.status(500).send({ message: 'Error registering user' });
    }
});

app.listen(3000, () => {
    console.log('Server listening on port 3000');
});
