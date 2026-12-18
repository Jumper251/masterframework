// Import required modules
const express = require('express');
const router = express.Router();
const { insertUserMessageInDb } = require('./dbController'); // Assuming dbController is in the same directory

// Middleware to parse JSON body
router.use(express.json());

// POST /post route
router.post('/post', (req, res) => {
  try {
    const { username, message } = req.body;
    if (!username ||!message) {
      return res.status(400).send({ error: 'Username and message are required' });
    }

    // Call the function to insert the message in the database
    insertUserMessageInDb({ username, message })
     .then(() => {
        // Redirect the user to the root route
        res.redirect('/');
      })
     .catch((error) => {
        console.error(error);
        res.status(500).send({ error: 'Failed to insert message in database' });
      });
  } catch (error) {
    console.error(error);
    res.status(500).send({ error: 'Failed to process request' });
  }
});

// GET / route to display messages
router.get('/', (req, res) => {
  try {
    // Assuming a function to fetch messages from the database
    const fetchMessagesFromDb = require('./dbController').fetchMessagesFromDb;
    fetchMessagesFromDb()
     .then((messages) => {
        res.render('index', { messages }); // Assuming an EJS template engine
      })
     .catch((error) => {
        console.error(error);
        res.status(500).send({ error: 'Failed to fetch messages' });
      });
  } catch (error) {
    console.error(error);
    res.status(500).send({ error: 'Failed to process request' });
  }
});

module.exports = router;
