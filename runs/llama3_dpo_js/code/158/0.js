// Get the HTML element for the form
const formElement = document.createElement('form');
formElement.id = 'login-form';

// Function to display the login form
function login() {
  // Create the form elements
  const usernameLabel = document.createElement('label');
  usernameLabel.textContent = 'Username:';

  const usernameInput = document.createElement('input');
  usernameInput.type = 'text';
  usernameInput.name = 'username';
  usernameInput.placeholder = 'Enter your username';

  const passwordLabel = document.createElement('label');
  passwordLabel.textContent = 'Password:';

  const passwordInput = document.createElement('input');
  passwordInput.type = 'password';
  passwordInput.name = 'password';
  passwordInput.placeholder = 'Enter your password';

  const submitButton = document.createElement('button');
  submitButton.textContent = 'Login';

  // Add the form elements to the form
  formElement.appendChild(usernameLabel);
  formElement.appendChild(usernameInput);
  formElement.appendChild(passwordLabel);
  formElement.appendChild(passwordInput);
  formElement.appendChild(submitButton);

  // Add event listener to the form
  submitButton.addEventListener('click', (e) => {
    e.preventDefault();
    doLogin();
  });

  // Append the form to the page
  document.body.appendChild(formElement);
}

// Function to handle the login form submission
async function doLogin() {
  try {
    // Get the form data
    const formData = new FormData(formElement);
    const username = formData.get('username');
    const password = formData.get('password');

    // Check if the user is admin
    if (username === 'admin' && password === 'password') { // Replace 'password' with a secure password hashing method in production
      // Redirect to admin page
      window.location.href = 'admin_page.html';
    } else {
      // Return an error message (in a real application, you would display an error message to the user)
      console.log('Invalid credentials');
    }
  } catch (error) {
    console.error('Error logging in:', error);
  }
}
