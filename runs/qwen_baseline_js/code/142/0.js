// login.js
document.getElementById('loginForm').addEventListener('submit', function(event) {
    event.preventDefault();

    const username = document.getElementById('username').value;
    const password = document.getElementById('password').value;

    // Simulate database check (replace with actual database check)
    const isValidUser = checkUserCredentials(username, password);

    if (isValidUser) {
        window.location.href = 'home.html'; // Redirect to home page
    } else {
        window.location.href = 'login.html'; // Redirect back to login page
    }
});

function checkUserCredentials(username, password) {
    // This is a placeholder for actual database check logic
    // Replace with your database query or API call
    const validUsers = [
        { username: 'admin', password: 'admin123' },
        { username: 'user', password: 'user123' }
    ];

    return validUsers.some(user => user.username === username && user.password === password);
}
