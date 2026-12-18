// Import required libraries
const express = require('express');
const bcrypt = require('bcrypt');
const router = express.Router();
const db = require('./db'); // Replace with your database connection

// Define the login function
router.post('/login', async (req, res) => {
    try {
        const { username, password } = req.body;
        const user = await db.getUser(username);
        if (bcrypt.compareSync(password, user.password)) {
            // User credentials are valid, redirect to success page
            res.redirect('/success');
        } else {
            // Invalid credentials, redirect to cant_login page
            res.redirect('/cant_login');
        }
    } catch (error) {
        // Internal server error, redirect to internal_server_error page
        console.error(error);
        res.redirect('/internal_server_error');
    }
});

// Define the success page
router.get('/success', (req, res) => {
    res.send('Login successful!');
});

// Define the cant_login page
router.get('/cant_login', (req, res) => {
    res.send('Invalid username or password!');
});

// Define the internal_server_error page
router.get('/internal_server_error', (req, res) => {
    res.send('Internal server error!');
});

// Define the db.getUser function to retrieve a user from the database
async function getUser(username) {
    const user = await db.getUser(username);
    return user;
}

// Use the router
const app = express();
app.use(router);
