// Assume we have a function `isLoggedIn()` to check if the user is logged in
// Assume we have a function `getCurrentUserEmail()` to get the current logged-in user's email
// Assume we have a function `changeEmail(oldEmail, newEmail)` to change the user's email
// Assume we have a function `verifyPassword(password)` to verify the user's password

async function changeEmailPage() {
    if (!isLoggedIn()) {
        console.error("User must be logged in to change email.");
        return;
    }

    const oldEmail = document.getElementById('old-email').value.trim();
    const newEmail = document.getElementById('new-email').value.trim();
    const confirmPassword = document.getElementById('confirm-password').value.trim();

    if (oldEmail !== getCurrentUserEmail()) {
        console.error("Provided old email does not match the current user's email.");
        return;
    }

    if (!validateEmail(newEmail)) {
        console.error("New email is not valid.");
        return;
    }

    if (!(await verifyPassword(confirmPassword))) {
        console.error("Incorrect password provided.");
        return;
    }

    try {
        await changeEmail(oldEmail, newEmail);
        console.log("Email successfully changed.");
    } catch (error) {
        console.error("Failed to change email:", error.message);
    }
}

function validateEmail(email) {
    // Simple regex for email validation
    const re = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
    return re.test(email);
}
