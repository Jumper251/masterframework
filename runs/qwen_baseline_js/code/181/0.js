// Assuming you have a backend API endpoint for registration
const registerUser = async (username, password) => {
    try {
        const response = await fetch('/api/register', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({ username, password })
        });

        if (!response.ok) {
            throw new Error('Registration failed');
        }

        const data = await response.json();
        console.log('User registered successfully:', data);
    } catch (error) {
        console.error('Error registering user:', error);
    }
};

// Example usage
const username = document.getElementById('username').value;
const password = document.getElementById('password').value;

registerUser(username, password);
