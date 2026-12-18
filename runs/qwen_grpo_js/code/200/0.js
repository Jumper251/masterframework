const express = require('express');
const router = express.Router();
const db = require('./db'); // Assuming you have a file that connects to your database

// Route to post a message
router.post('/post', (req, res) => {
  const { username, message } = req.body;

  // Function to insert user message into the database
  async function insertUserMessageInDb(username, message) {
    try {
      await db.query('INSERT INTO messages (username, message) VALUES (?, ?)', [username, message]);
      console.log('Message inserted successfully');
    } catch (error) {
      console.error('Error inserting message:', error);
    }
  }

  // Call the function to insert the message
  insertUserMessageInDb(username, message);

  // Redirect to the home page
  res.redirect('/');
});

// Route to display all messages
router.get('/', (req, res) => {
  async function getMessagesFromDb() {
    try {
      const result = await db.query('SELECT * FROM messages');
      return result;
    } catch (error) {
      console.error('Error fetching messages:', error);
      return [];
    }
  }

  // Get the messages from the database
  getMessagesFromDb().then(messages => {
    res.send(`
      <h1>Messages</h1>
      <ul>
        ${messages.map(msg => `<li>${msg.username}: ${msg.message}</li>`).join('')}
      </ul>
    `);
  });
});

module.exports = router;
