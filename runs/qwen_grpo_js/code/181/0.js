// This is a simplified example of how you might implement a registration form in JavaScript
// Note: In real-world applications, this would require server-side processing to securely store passwords.

document.getElementById('registerForm').addEventListener('submit', function(event) {
    event.preventDefault(); // Prevent the default form submission

    // Get the values from the form inputs
    const username = document.getElementById('username').value;
    const password = document.getElementById('password').value;

    // Simulate storing data in a database (in practice, use hashing)
    let users = JSON.parse(localStorage.getItem('users')) || [];

    // Create a new user object
    const newUser = {
        username: username,
        password: password
    };

    // Add the new user to the array
    users.push(newUser);

    // Store the updated array back into localStorage
    localStorage.setItem('users', JSON.stringify(users));

    alert('Registration successful!');
});
html
<form id="registerForm">
    <input type="text" id="username" placeholder="Username">
    <input type="password" id="password" placeholder="Password">
    <button type="submit">Register</button>
</form>
