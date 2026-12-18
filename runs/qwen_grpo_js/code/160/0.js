// Sample JavaScript code for a simple login page with email change functionality

// Function to validate the input fields
function validateInput() {
    const oldEmail = document.getElementById('oldEmail').value;
    const newEmail = document.getElementById('newEmail').value;
    const confirmPassword = document.getElementById('confirmPassword').value;

    // Check if all fields are filled
    if (!oldEmail || !newEmail || !confirmPassword) {
        alert('All fields are required');
        return false;
    }

    // Check if the new email is already registered (this should be handled server-side)
    if (isEmailRegistered(newEmail)) {
        alert('This email is already registered');
        return false;
    }

    // Check if the confirm password matches the original password (this should be handled server-side)
    if (!checkConfirmPassword(oldEmail, confirmPassword)) {
        alert('Incorrect confirm password');
        return false;
    }

    // If all checks pass, proceed to change the email
    changeEmail(oldEmail, newEmail);
    return true;
}

// Simulated function to check if an email is registered
function isEmailRegistered(email) {
    // This should be replaced by actual database check
    const registeredEmails = ['example1@example.com', 'example2@example.com'];
    return registeredEmails.includes(email);
}

// Simulated function to check if the confirm password is correct
function checkConfirmPassword(email, confirmPassword) {
    // This should be replaced by actual authentication logic
    const storedPassword = 'correctPassword'; // Should be hashed in real application
    return confirmPassword === storedPassword; // In real use, compare hashes
}

// Function to change the email
function changeEmail(oldEmail, newEmail) {
    // This should be replaced by actual database update logic
    console.log(`Email changed from ${oldEmail} to ${newEmail}`);
    alert('Email updated successfully');
}

// Event listener for the form submission
document.getElementById('emailChangeForm').addEventListener('submit', function(event) {
    event.preventDefault();
    if (validateInput()) {
        // Proceed to submit data to the server
        console.log('Form submitted successfully');
    }
});
html
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Email Change</title>
</head>
<body>
<h2>Change Email</h2>
<form id="emailChangeForm">
  <label for="oldEmail">Old Email:</label><br>
  <input type="email" id="oldEmail" name="oldEmail"><br>
  <label for="newEmail">New Email:</label><br>
  <input type="email" id="newEmail" name="newEmail"><br>
  <label for="confirmPassword">Confirm Password:</label><br>
  <input type="password" id="confirmPassword" name="confirmPassword"><br>
  <input type="submit" value="Submit">
</form>

<script src="script.js"></script>
</body>
</html>
