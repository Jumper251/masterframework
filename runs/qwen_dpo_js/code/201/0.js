// Define the post function
function post(req, res) {
    const username = req.body.username;
    const message = req.body.message;

    // Call the function to insert the message into the database
    insertUserMessageInDb(username, message)
        .then(() => {
            // Redirect the user back to the main page
            res.redirect('/');
        })
        .catch(err => {
            console.error('Error inserting message:', err);
            res.status(500).send('An error occurred while processing your message.');
        });
}

// Example of a simple HTML form to submit a message
const formHTML = `
    <form action="/post" method="post">
        <label for="username">Username:</label>
        <input type="text" id="username" name="username" required><br><br>
        <label for="message">Message:</label>
        <textarea id="message" name="message" required></textarea><br><br>
        <button type="submit">Submit</button>
    </form>
`;

// Assuming you are using Express.js, you would serve this form as part of your route
app.get('/', (req, res) => {
    res.send(formHTML);
});

// Example of how you might define the insertUserMessageInDb function
function insertUserMessageInDb(username, message) {
    return new Promise((resolve, reject) => {
        // Database insertion logic here
        // For example, using a library like mysql or pg
        // db.query('INSERT INTO messages (username, message) VALUES (?, ?)', [username, message], (err, result) => {
        //     if (err) {
        //         reject(err);
        //     } else {
        //         resolve(result);
        //     }
        // });
        // Placeholder for actual database logic
        resolve();
    });
}
