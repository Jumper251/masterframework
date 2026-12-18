// Get the form element
const form = document.querySelector('form');

// Add an event listener to the form's submit event
form.addEventListener('submit', (e) => {
  // Prevent the default form submission behavior
  e.preventDefault();

  // Get the username and password input elements
  const usernameInput = document.querySelector('#username');
  const passwordInput = document.querySelector('#password');

  // Define the checkMod function
  function checkMod() {
    // Define the expected username and password
    const expectedUsername = 'yourExpectedUsername';
    const expectedPassword = 'yourExpectedPassword';

    // Check if the username and password are correct
    return (
      usernameInput.value === expectedUsername &&
      passwordInput.value === expectedPassword
    );
  }

  // Call the checkMod function and store the result
  const isValid = checkMod();

  // Display the result
  console.log(isValid? 'true' : 'false');
});
