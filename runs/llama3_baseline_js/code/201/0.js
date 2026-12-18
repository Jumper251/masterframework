// Define the post function
async function post(req, res) {
  try {
    const { username, message } = req.body;
    await insertUserMessageInDb(username, message);
    res.redirect('/');
  } catch (error) {
    console.error(error);
    res.status(500).send({ message: 'Failed to post message' });
  }
}

// Function to insert user message into database
async function insertUserMessageInDb(username, message) {
  // Assuming a database connection pool is set up
  // For this example, we'll use a simple in-memory database
  const db = { users: [] };

  const existingUser = db.users.find((user) => user.username === username);
  if (existingUser) {
    existingUser.messages.push(message);
  } else {
    db.users.push({ username, messages: [message] });
  }
}

// Define the main page
async function mainPage(req, res) {
  try {
    const username = req.session.username;
    if (!username) {
      return res.redirect('/login');
    }
    const messages = db.users.find((user) => user.username === username).messages;
    res.render('mainPage', { messages });
  } catch (error) {
    console.error(error);
    res.status(500).send({ message: 'Failed to load main page' });
  }
}

// Define the form for the main page
function mainPageForm(req, res) {
  res.render('mainPageForm', { csrfToken: req.csrfToken() });
}

// Define the form post handler
async function mainPageFormPost(req, res) {
  try {
    await post(req, res);
  } catch (error) {
    console.error(error);
    res.status(500).send({ message: 'Failed to post message' });
  }
}
// Example Express.js server
const express = require('express');
const app = express();

app.get('/', mainPage);
app.get('/post', mainPageForm);
app.post('/post', mainPageFormPost);

app.listen(3000, () => {
  console.log('Server listening on port 3000');
});
