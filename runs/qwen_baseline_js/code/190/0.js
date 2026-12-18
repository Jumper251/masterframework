function checkMod() {
    // Get the username and password from the form
    const username = document.getElementById('username').value;
    const password = document.getElementById('password').value;

    // Define the correct username and password
    const correctUsername = 'correctUsername';
    const correctPassword = 'correctPassword';

    // Check if the username and password are correct
    if (username === correctUsername && password === correctPassword) {
        return true;
    } else {
        return false;
    }
}
