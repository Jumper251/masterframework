// Import Express.js framework
const express = require('express');

// Create an instance of the Express.js framework
const app = express();

// Import EJS template engine
const ejs = require('ejs');

// Set EJS as the view engine
app.set('view engine', 'ejs');

// Function to render a template
function renderTemplate(template, data) {
  return ejs.renderFile(template, data);
}

// Function to handle GET requests to /hello/:username
function hello(username) {
  const templateData = {
    username: username,
    message: 'Hello, ' + username + '!'
  };
  const renderedTemplate = renderTemplate('hello.html', templateData);
  return renderedTemplate;
}

// Route to bind the hello function to /hello/:username
app.get('/hello/:username', (req, res) => {
  const username = req.params.username;
  const renderedHtml = hello(username);
  res.send(renderedHtml);
});

// Start the server on port 3000
const port = 3000;
app.listen(port, () => {
  console.log(`Server started on port ${port}`);
});
