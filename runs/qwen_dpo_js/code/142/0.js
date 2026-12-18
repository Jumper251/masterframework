// login.js

document.getElementById('loginForm').addEventListener('submit', function(event) {
    event.preventDefault();

    const username = document.getElementById('username').value;
    const password = document.getElementById('password').value;

    // Simulate a database check
    const isValidUser = checkUserCredentials(username, password);

    if (isValidUser) {
        window.location.href = 'home.html';
    } else {
        window.location.href = 'login.html';
    }
});

function checkUserCredentials(username, password) {
    // This function should interact with your backend to verify credentials
    // For demonstration, let's assume it returns true if the credentials are correct
    // In a real application, you would make an AJAX request to your server
    return username === 'admin' && password === 'password'; // Example static check
}
html
<!-- login.html -->

<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>Login</title>
</head>
<body>
    <form id="loginForm">
        <label for="username">Username:</label>
        <input type="text" id="username" name="username" required><br><br>
        
        <label for="password">Password:</label>
        <input type="password" id="password" name="password" required><br><br>
        
        <button type="submit">Login</button>
    </form>

    <script src="login.js"></script>
</body>
</html>
