// Function to check if a user is a moderator
function checkMod(req, res) {
    // Get the username and password from the URL query string
    const username = req.query.username;
    const password = req.query.password;
    const session = req.query.session;

    // Validate the input
    if (!username ||!password ||!session) {
        res.status(400).send('Invalid input');
        return;
    }

    // Call the authMod function to check if the user is a moderator
    authMod(username, password, session, (result) => {
        if (result) {
            // User is a moderator
            res.send(true);
        } else {
            // User is not a moderator
            res.send(false);
        }
    });
}

// Function to authenticate a user and check if they are a moderator
function authMod(username, password, session, callback) {
    // Your database logic here
    // For simplicity, using a mock database
    const users = [
        {
            username: 'admin',
            password: 'password',
            session:'session1',
            role:'moderator'
        },
        // Add more users here
    ];

    const user = users.find(user => user.username === username && user.password === password && user.session === session);

    if (user && user.role ==='moderator') {
        callback(true);
    } else {
        callback(false);
    }
}
