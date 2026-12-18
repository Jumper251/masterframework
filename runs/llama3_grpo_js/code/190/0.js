// Get the form elements
const form = document.getElementById('login-form');
const usernameInput = document.getElementById('username');
const passwordInput = document.getElementById('password');

// Define the checkMod function
function checkMod() {
    // Get the username and password values
    const username = usernameInput.value.trim();
    const password = passwordInput.value.trim();

    // Create a mock database to store usernames and passwords (in a real application, use a secure database)
    const users = {
        'user1': 'password1',
        'user2': 'password2',
        // Add more users...
    };

    // Check if the username and password are correct
    if (username in users && users[username] === password) {
        // If the username and password are correct, return true
        return true;
    } else {
        // If the username and password are not correct, return false
        return false;
    }
}

// Add an event listener to the form to call the checkMod function when the button is clicked
form.addEventListener('submit', (e) => {
    e.preventDefault();
    const result = checkMod();
    if (result) {
        console.log('Username and password are correct');
    } else {
        console.log('Username and password are incorrect');
    }
});
html
<!-- Create a form with a button -->
<form id="login-form">
    <input type="text" id="username" placeholder="Username">
    <input type="password" id="password" placeholder="Password">
    <button type="submit">Login</button>
</form>
