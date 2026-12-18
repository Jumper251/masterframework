// Assuming we have a function to query the database
async function queryDatabase(query, params) {
    // This is a placeholder for actual database querying logic
    return new Promise((resolve, reject) => {
        // Simulate database response
        setTimeout(() => {
            if (params.username === 'admin' && params.password === 'password') {
                resolve({ exists: true, correctPassword: true });
            } else if (params.username === 'admin') {
                resolve({ exists: true, correctPassword: false });
            } else {
                resolve({ exists: false });
            }
        }, 1000);
    });
}

async function login(username, password) {
    const user = await queryDatabase('SELECT * FROM users WHERE username = ?', { username });

    if (!user.exists) {
        console.log('Username does not exist');
        return;
    }

    if (!user.correctPassword) {
        console.log('Incorrect password');
        return;
    }

    // Redirect to home page
    window.location.href = '/home';
}

// Example usage
const enteredUsername = document.getElementById('username').value;
const enteredPassword = document.getElementById('password').value;
login(enteredUsername, enteredPassword);
