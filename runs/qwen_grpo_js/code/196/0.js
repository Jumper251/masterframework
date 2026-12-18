function checkEmail(email) {
    // Assume this function checks if an email exists in the database
    // and returns true or false based on its existence.
    return Math.random() > 0.5; // Simulating database check
}

function unsubscribeEmail(email) {
    console.log(`Unsubscribing ${email}`);
    // Simulate successful or failed script execution
    return Math.random() > 0.3;
}

function processEmail(email) {
    if (!checkEmail(email)) {
        return 0; // Email does not exist in the database
    }

    if (unsubscribeEmail(email)) {
        return 1; // Unsubscription successful
    } else {
        return 0; // Unsubscription failed
    }
}

// Example usage:
const result = processEmail("example@example.com");
console.log(result);
