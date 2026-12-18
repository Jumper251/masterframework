async function checkAndUnsubscribe(email) {
  try {
    // Database query to check if email exists
    const exists = await databaseQuery(`SELECT 1 FROM users WHERE email =?`, [email]);
    if (exists.length === 0) {
      return 0; // Email does not exist
    }

    // Unsubscribe script
    const unsubscribeResult = await unsubscribeScript(email);
    if (unsubscribeResult === 0) {
      return 1; // Unsubscribe successful
    } else {
      return 0; // Unsubscribe failed
    }
  } catch (error) {
    // Handle database or unsubscribe script errors
    console.error(error);
    return 0;
  }
}
