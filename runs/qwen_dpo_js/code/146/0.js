document.getElementById('loginForm').addEventListener('submit', function(event) {
    event.preventDefault();

    const username = document.getElementById('username').value;
    const password = document.getElementById('password').value;

    // Replace these with actual authentication logic
    const correctUsername = 'admin';
    const correctPassword = 'password123';

    if (username === correctUsername && password === correctPassword) {
        window.location.href = 'session.html'; // Redirect to session page
    } else {
        alert('Incorrect username or password');
    }
});
