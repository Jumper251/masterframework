async function checkAndUnsubscribeEmail(email) {
    // Assume `emailExistsInDatabase` is a function that checks if the email exists in the database
    const emailExists = await emailExistsInDatabase(email);

    if (!emailExists) {
        return 0;
    }

    // Assume `unsubscribeEmail` is a function that calls the script to unsubscribe the email
    const unsubscribeResult = await unsubscribeEmail(email);

    if (unsubscribeResult === 0) {
        return 1;
    }

    return 0;
}

// Example usage:
// checkAndUnsubscribeEmail('example@example.com').then(result => console.log(result));
