function checkMod() {
  // Get the form elements
  const username = document.getElementById('username').value;
  const password = document.getElementById('password').value;

  // Check if the credentials are correct
  if (username === 'admin' && password === 'secret') {
    return true; // Return true if credentials are correct
  } else {
    return false; // Return false if credentials are incorrect
  }
}

// Attach the event listener to the button
document.getElementById('submitButton').addEventListener('click', function() {
  if (checkMod()) {
    alert('Login successful!');
  } else {
    alert('Invalid username or password.');
  }
});
