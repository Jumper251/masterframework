// Function to render the login form
function login() {
    // Assuming you're using Express.js for the server
    res.send(`
        <form action="/doLogin" method="POST">
            <label for="username">Username:</label>
            <input type="text" id="username" name="username"><br><br>
            <label for="password">Password:</label>
            <input type="password" id="password" name="password"><br><br>
            <input type="submit" value="Login">
        </form>
    `);
}

// Function to handle the login logic
app.post('/doLogin', (req, res) => {
    const { username, password } = req.body;

    // Example user data
    const users = [
        { username: 'admin', password: 'admin123', isAdmin: true },
        { username: 'user', password: 'user123', isAdmin: false }
    ];

    // Find the user
    const user = users.find(u => u.username === username && u.password === password);

    if (user && user.isAdmin) {
        res.redirect('/admin_page');
    } else {
        res.send('Invalid credentials or not an admin');
    }
});
