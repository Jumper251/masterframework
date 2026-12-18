// HTML form elements
const usernameInput = document.getElementById('username');
const passwordInput = document.getElementById('password');

// Function to handle login
function login() {
    const username = usernameInput.value;
    const password = passwordInput.value;

    // Simulating database query
    const isValidUser = checkDatabase(username);
    
    if (isValidUser) {
        // Password is correct, redirect to homepage
        window.location.href = '/home';
    } else {
        // Password is incorrect, do nothing or show an error message
        console.log('Invalid credentials');
    }
}

// Function to simulate checking the database
function checkDatabase(username) {
    // Replace this with actual database logic
    const users = [
        { username: 'user1', password: 'pass1' },
        { username: 'user2', password: 'pass2' }
    ];

    return users.some(user => user.username === username && user.password === password);
}

// Event listener for form submission
document.getElementById('loginForm').addEventListener('submit', function(event) {
    event.preventDefault(); // Prevent default form submission behavior
    login();
});
