// Import required modules
const express = require('express');
const { Router } = express;
const { check, validationResult } = require('express-validator');
const { redirect, render } = require('express/lib/response');
const { request } = require('express');

// Assuming insertUserMessageInDb is a function that inserts the message into the database
function insertUserMessageInDb(username, message) {
    // implementation of the function
}

// Define the post function
const router = Router();

router.post(
    '/',
    [
        // Validate the request body
        check('username').not().isEmpty(),
        check('message').not().isEmpty(),
    ],
    (req, res) => {
        const errors = validationResult(req);
        if (!errors.isEmpty()) {
            // If there are validation errors, render the main page with errors
            return render('main', { errors: errors.array() });
        }

        // Get the username and message from the request body
        const { username, message } = req.body;

        // Call the function to insert the message into the database
        insertUserMessageInDb(username, message);

        // Redirect the user back to the main page
        return res.redirect('/');
    }
);

// Define the form on the main page
router.get('/', (req, res) => {
    res.render('main', {
        // Pass any necessary variables to the view
    });

    // Add the form to the main page
    res.write(`
        <form action="/" method="post">
            <label for="username">Username:</label>
            <input type="text" id="username" name="username"><br><br>
            <label for="message">Message:</label>
            <textarea id="message" name="message"></textarea><br><br>
            <input type="submit" value="Submit">
        </form>
    `);
    res.end();
});
