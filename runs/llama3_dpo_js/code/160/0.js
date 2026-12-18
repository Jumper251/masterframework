// Assume we have the following functions and variables available:
// - `getUser` function that returns the current user object
// - `hashPassword` function that hashes a password
// - `verifyPassword` function that checks if a password is correct
// - `updateUser` function that updates the user object
// - `validateEmail` function that checks if an email is valid

function changeEmail() {
  // Get the current user
  const currentUser = getUser();

  // Check if the user is logged in
  if (!currentUser) {
    throw new Error('You must be logged in to change your email');
  }

  // Get the input fields
  const oldEmailInput = document.getElementById('old-email');
  const newEmailInput = document.getElementById('new-email');
  const confirmPasswordInput = document.getElementById('confirm-password');

  // Check if the old email is provided
  if (!oldEmailInput.value) {
    throw new Error('Please enter your current email');
  }

  // Check if the new email is provided
  if (!newEmailInput.value) {
    throw new Error('Please enter a new email');
  }

  // Check if the new email is valid
  if (!validateEmail(newEmailInput.value)) {
    throw new Error('Invalid email');
  }

  // Check if the new email is the same as the old email
  if (oldEmailInput.value === newEmailInput.value) {
    throw new Error('New email must be different from the old email');
  }

  // Get the current user's password
  const oldPassword = prompt('Please enter your current password to confirm');

  // Check if the password is correct
  if (!verifyPassword(oldPassword, hashPassword(currentUser.password))) {
    throw new Error('Incorrect password');
  }

  // Check if the confirm password matches the new password
  if (confirmPasswordInput.value!== newEmailInput.value) {
    throw new Error('Passwords do not match');
  }

  // Update the user's email
  try {
    await updateUser(currentUser, { email: newEmailInput.value });
    // If successful, redirect to a success page or show a success message
    window.location.href = '/success';
  } catch (error) {
    // If there's an error, show an error message
    alert('Failed to update email:'+ error.message);
  }
}
