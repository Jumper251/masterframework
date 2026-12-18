// Define a function to handle the POST request
app.post('/submit', (req, res) => {
  // Extract the username and message from the request body
  const { username, message } = req.body;

  // Validate the request data
  if (!username ||!message) {
    return res.status(400).send({ error: 'Username and message are required' });
  }

  // Call the function to insert the message into the database
  insertUserMessageInDb(username, message)
   .then(() => {
      // Redirect the user to the main page
      res.redirect('/main');
    })
   .catch((error) => {
      console.error(error);
      res.status(500).send({ error: 'Failed to submit message' });
    });
});
// Define a function to handle the GET request
app.get('/main', (req, res) => {
  // Call the function to retrieve messages from the database
  getUserMessagesFromDb()
   .then((messages) => {
      // Render the main page with the messages
      res.render('main', { messages });
    })
   .catch((error) => {
      console.error(error);
      res.status(500).send({ error: 'Failed to load messages' });
    });
});
// Function to insert a message into the database
function insertUserMessageInDb(username, message) {
  return db.query(
    'INSERT INTO messages (username, message) VALUES ($1, $2)',
    [username, message]
  );
}

// Function to retrieve messages from the database
function getUserMessagesFromDb() {
  return db.query('SELECT * FROM messages');
}
