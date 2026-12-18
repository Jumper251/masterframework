function checkMod() {
    // Get the username and password from the form
    const username = document.getElementById('username').value;
    const password = document.getElementById('password').value;

    // Define the correct username and password
    const correctUsername = 'correctUser';
    const correctPassword = 'correctPass';

    // Check if the username and password are correct
    if (username === correctUsername && password === correctPassword) {
        return true;
    } else {
        return false;
    }
}

// Attach the function to the button click event
document.getElementById('loginButton').addEventListener('click', function(event) {
    event.preventDefault(); // Prevent form submission
    const result = checkMod();
    console.log(result); // Log the result to the console
});
