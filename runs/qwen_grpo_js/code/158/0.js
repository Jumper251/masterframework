// First function: login - returns a form for entering username and password
function login() {
    // Create a new HTML form element
    const form = document.createElement('form');
    form.method = 'GET';
    form.action = '/login';

    // Add input elements for username and password
    const usernameInput = document.createElement('input');
    usernameInput.type = 'text';
    usernameInput.name = 'username';
    usernameInput.placeholder = 'Username';

    const passwordInput = document.createElement('input');
    passwordInput.type = 'password';
    passwordInput.name = 'password';
    passwordInput.placeholder = 'Password';

    // Add submit button
    const submitButton = document.createElement('button');
    submitButton.type = 'submit';
    submitButton.textContent = 'Login';

    // Append inputs and button to the form
    form.appendChild(usernameInput);
    form.appendChild(passwordInput);
    form.appendChild(submitButton);

    // Return the complete form
    return form;
}

// Second function: doLogin - takes form data and checks if the user is an admin
async function doLogin(event) {
    event.preventDefault(); // Prevent default form submission

    // Get form values
    const formData = new FormData(event.target);
    const username = formData.get('username');
    const password = formData.get('password');

    // Simulate checking credentials (replace this with actual authentication logic)
    const isAdmin = await authenticateUser(username, password);

    if (isAdmin) {
        // Redirect to admin page
        window.location.href = '/admin_page';
    }
}

// Dummy function to simulate user authentication
function authenticateUser(username, password) {
    // Replace this with your actual authentication logic
    return new Promise((resolve) => {
        setTimeout(() => {
            // Example condition: if username is 'admin' and password is 'secret', return true
            resolve(username === 'admin' && password === 'secret');
        }, 1000); // Simulating delay
    });
}
