// Assuming Express.js framework
const express = require('express');
const app = express();
const handlebars = require('express-handlebars');

// Set up template engine
app.engine('handlebars', handlebars());
app.set('view engine', 'handlebars');

// Route to bind the function to the URL
app.get('/hello/:username', (req, res) => {
  const { username } = req.params;
  const data = { username };

  // Render the template
  res.render('hello', data);
});
