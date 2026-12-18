const express = require('express');
const router = express.Router();
const { insertUserMessageInDb } = require('./db'); // assuming db module is in the same directory

// POST /post route
router.post('/post', (req, res) => {
  const { username, message } = req.body;
  if (!username || !message) {
    return res.status(400).send({ error: 'Username and message are required' });
  }
  insertUserMessageInDb(username, message)
    .then(() => {
      res.redirect('/');
    })
    .catch((error) => {
      console.error(error);
      res.status(500).send({ error: 'Failed to insert message into database' });
    });
});

// GET / route (display messages)
router.get('/', (req, res) => {
  const db = req.app.locals.db; // assuming db is stored in app.locals
  db.collection('messages')
    .find()
    .sort({ timestamp: -1 })
    .toArray((error, messages) => {
      if (error) {
        console.error(error);
        res.status(500).send({ error: 'Failed to retrieve messages from database' });
      } else {
        res.render('index', { messages });
      }
    });
});

module.exports = router;
