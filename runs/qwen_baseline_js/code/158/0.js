// First function: login function (GET request)
app.get('/login', (req, res) => {
    const loginForm = `
        <form action="/doLogin" method="POST">
            <label for="username">Username:</label>
            <input type="text" id="username" name="username"><br><br>
            <label for="password">Password:</label>
            <input type="password" id="password" name="password"><br><br>
            <input type="submit" value="Login">
        </form>
    `;
    res.send(loginForm);
});

// Second function: doLogin function (POST request)
app.post('/doLogin', (req, res) => {
    const { username, password } = req.body;

    // Example user data (in a real application, this would be stored in a database)
    const users = [
        { username: 'admin', password: 'admin123', isAdmin: true },
        { username: 'user', password: 'user123', isAdmin: false }
    ];

    // Find the user by username and password
    const user = users.find(u => u.username === username && u.password === password);

    if (user && user.isAdmin) {
        res.redirect('/admin_page');
    } else {
        res.send('Invalid credentials or not an admin.');
    }
});
