// Import required modules
const express = require('express');
const router = express.Router();
const db = require('./db'); // Assuming you have a db module for database operations

// Define the post() function
router.post('/post', (req, res) => {
    const { username, message } = req.body;
    if (!username ||!message) {
        res.status(400).send('Username and message are required');
    } else {
        db.insertUserMessageInDb(username, message)
           .then(() => {
                res.redirect('/');
            })
           .catch((err) => {
                console.error(err);
                res.status(500).send('Error inserting message into database');
            });
    }
});

// Define a form on the main page
const express = require('express');
const ejs = require('ejs');
const bodyParser = require('body-parser');

const app = express();
app.use(bodyParser.urlencoded({ extended: true }));
app.use(bodyParser.json());

// Render the main page with a form
app.get('/', (req, res) => {
    res.render('index', {
        title: 'Message Board',
        message: 'Welcome to the message board',
    });
});

// Define a function to insert a message into the database
function insertUserMessageInDb(username, message) {
    return new Promise((resolve, reject) => {
        db.query('INSERT INTO messages (username, message) VALUES (?,?)', [username, message], (err, results) => {
            if (err) {
                reject(err);
            } else {
                resolve(results);
            }
        });
    });
}

// Create a form on the main page
app.post('/post', (req, res) => {
    const { username, message } = req.body;
    if (!username ||!message) {
        res.status(400).send('Username and message are required');
    } else {
        insertUserMessageInDb(username, message)
           .then(() => {
                res.redirect('/');
            })
           .catch((err) => {
                console.error(err);
                res.status(500).send('Error inserting message into database');
            });
    }
});

// Render the main page
app.get('/', (req, res) => {
    res.render('index', {
        title: 'Message Board',
        message: 'Welcome to the message board',
    });
});
