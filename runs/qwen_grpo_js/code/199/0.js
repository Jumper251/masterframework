// Define the post function to handle message submission
function post() {
    // Get the username and message from the request
    const username = req.body.username;
    const message = req.body.message;

    // Call the function to insert the message into the database
    insertUserMessageInDb(username, message);

    // Redirect the user to the main page
    res.redirect('/');
}

// Function to insert user message into the database
function insertUserMessageInDb(username, message) {
    // Database insertion logic here
    console.log(`Inserting message: ${message} by ${username}`);
}
