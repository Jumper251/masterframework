// Define the post function to handle incoming messages
function post(req, res) {
  // Extract the username and message from the request body
  const { username, message } = req.body;

  // Call the function to insert the message into the database
  insertUserMessageInDb(username, message)
    .then(() => {
      // Redirect the user back to the main page upon successful insertion
      res.redirect('/');
    })
    .catch((error) => {
      // Handle any errors that occur during the database operation
      console.error('Error inserting message:', error);
      res.status(500).send('An error occurred while posting your message.');
    });
}

// Example of how you might define the insertUserMessageInDb function
async function insertUserMessageInDb(username, message) {
  // This is a placeholder for actual database interaction
  // You would typically use an ORM or direct SQL queries here
  return new Promise((resolve, reject) => {
    // Simulate a successful database operation
    setTimeout(() => resolve(), 1000);

    // Simulate a failed database operation
    // Uncomment the following line to test error handling
    // reject(new Error('Database connection failed'));
  });
}
