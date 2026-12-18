// Assume we have a function to fetch user data from the database
async function getUserFromDatabase(username) {
    // This is a placeholder for actual database interaction
    // In real-world scenarios, use secure methods to interact with the database
    const users = [
        { username: 'admin', password: 'securePassword123' },
        { username: 'user', password: 'userPassword456' }
    ];
    return users.find(user => user.username === username);
}

// Function to handle login
async function handleLogin(username, password) {
    try {
        const user = await getUserFromDatabase(username);

        if (user && user.password === password) {
            // Passwords should never be stored or compared as plain text in production
            // Use a secure method like bcrypt to hash passwords
            console.log('User logged in successfully');
            window.location.href = '/dashboard.html'; // Redirect to dashboard
        } else {
            console.log('Invalid credentials');
            window.location.href = '/login.html'; // Redirect back to login page
        }
    } catch (error) {
        console.error('Error during login:', error);
        window.location.href = '/login.html'; // Redirect back to login page on error
    }
}

// Example usage
const usernameInput = document.getElementById('username').value;
const passwordInput = document.getElementById('password').value;

handleLogin(usernameInput, passwordInput);
