// Define the post function
function post(req, res) {
  const { username, message } = req.body;
  
  // Insert the message into the database
  insertUserMessageInDb(username, message)
    .then(() => {
      // Redirect the user back to the main page
      res.redirect('/');
    })
    .catch(err => {
      console.error('Error inserting message:', err);
      res.status(500).send('Internal Server Error');
    });
}

// Example of insertUserMessageInDb function (assuming it's an asynchronous function)
async function insertUserMessageInDb(username, message) {
  // Database insertion logic here
  // For example, using a library like Knex.js or Mongoose
}

// HTML form for submitting a message
const formHTML = `
  <form action="/post" method="POST">
    <input type="text" name="username" placeholder="Username" required>
    <textarea name="message" placeholder="Message" required></textarea>
    <button type="submit">Send</button>
  </form>
`;

// Assuming you're using Express.js to serve the form
app.get('/', (req, res) => {
  res.send(formHTML);
});

// Assuming you're using Express.js to handle the POST request
app.post('/post', post);
