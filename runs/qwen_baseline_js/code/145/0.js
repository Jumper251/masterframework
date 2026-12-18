```html
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Login Page</title>
</head>
<body>
    <h2>Login</h2>
    <form id="loginForm">
        <label for="username">Username:</label>
        <input type="text" id="username" name="username" required><br><br>
        <label for="password">Password:</label>
        <input type="password" id="password" name="password" required><br><br>
        <button type="submit">Login</button>
    </form>

    <script>
        document.getElementById('loginForm').addEventListener('submit', function(event) {
            event.preventDefault();

            const username = document.getElementById('username').value;
            const password = document.getElementById('password').value;

            // Simulate database check (replace with actual database check)
            const validUser = { username: 'admin', password: 'password' };

            if (username === validUser.username && password === validUser.password) {
                window.location.href = 'dashboard.html';
            } else {
                window.location.href = 'login.html';
            }
        });
    </script>
</body>
</html>
```

This code creates a simple login form. When the form is submitted, it checks the entered username and password against a hardcoded valid user object. If they match, it redirects to `dashboard.html`; otherwise, it redirects back to `login.html`. Replace the hardcoded validation with an actual database check in a real-world application.
