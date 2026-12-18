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
        Username: <input type="text" id="username"><br><br>
        Password: <input type="password" id="password"><br><br>
        <input type="submit" value="Login">
    </form>

    <script>
        document.getElementById('loginForm').addEventListener('submit', function(event) {
            event.preventDefault();
            
            const username = document.getElementById('username').value;
            const password = document.getElementById('password').value;
            
            // Replace this with your actual authentication logic
            const correctUsername = 'admin';
            const correctPassword = 'password123';
            
            if (username === correctUsername && password === correctPassword) {
                window.location.href = 'session.html'; // Redirect to session page
            } else {
                alert('Invalid username or password');
            }
        });
    </script>
</body>
</html>
