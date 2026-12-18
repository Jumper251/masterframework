// Assume we have a function `isLoggedIn()` to check if the user is logged in
// Assume we have a function `getCurrentUserEmail()` to get the current user's email
// Assume we have a function `updateUserEmail(oldEmail, newEmail)` to update the user's email
// Assume we have a function `verifyPassword(password)` to verify the user's password

async function changeEmail(oldEmail, newEmail, confirmPassword) {
    if (!isLoggedIn()) {
        throw new Error('User must be logged in to change email');
    }

    const currentUserEmail = getCurrentUserEmail();
    if (currentUserEmail !== oldEmail) {
        throw new Error('Provided old email does not match the current user\'s email');
    }

    if (!verifyPassword(confirmPassword)) {
        throw new Error('Incorrect confirm password');
    }

    // Assuming the email validation is done on the client side or server side before this function is called
    try {
        await updateUserEmail(oldEmail, newEmail);
        console.log('Email changed successfully');
    } catch (error) {
        console.error('Failed to change email:', error.message);
    }
}

// Example usage:
try {
    changeEmail('old@example.com', 'new@example.com', 'correctPassword');
} catch (error) {
    console.error(error.message);
}
