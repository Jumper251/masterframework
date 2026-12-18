// Import required modules
const express = require('express');
const path = require('path');
const router = express.Router();

// Import the express.static middleware
const static = require('serve-static');

// Create a static middleware to serve static files
const staticMiddleware = static(path.join(__dirname, 'public'));

// Use the static middleware to serve static files
router.use(staticMiddleware);

// Define the route to bind the hello function to the URL /hello/:username
router.get('/hello/:username', (req, res) => {
  // Get the username from the request URL parameter
  const username = req.params.username;

  // Render the hello.html template with the username
  res.render('hello', { username });
});

// Export the router to use it in the main application
module.exports = router;
html
<!DOCTYPE html>
<html>
  <head>
    <title>Hello {{ username }}</title>
  </head>
  <body>
    <h1>Hello, {{ username }}!</h1>
  </body>
</html>
const express = require('express');
const app = express();
const path = require('path');

// Create a template engine (EJS)
app.set('view engine', 'ejs');

// Set the view directory
app.set('views', path.join(__dirname, 'views'));

// Use the router
const router = require('./routes');
app.use(router);

// Start the server
app.listen(3000, () => {
  console.log('Server running on port 3000');
});
