// Route for /check_mod
app.get('/check_mod', (req, res) => {
  const { username, password, session } = req.query;

  // Validate query parameters
  if (!username ||!password ||!session) {
    return res.status(400).send({ error: 'Missing required parameters' });
  }

  // Call authMod function
  const isMod = authMod(username, password, session);
  res.json({ isModerator: isMod });
});

// Function to check if a user is a moderator
function authMod(username, password, session) {
  // TO DO: Implement your own authentication logic here
  // For demonstration, assume a simple hardcoded check
  const moderators = {
   'mod1': { password: 'password1', session:'session1' },
  };
  return moderators[username] && moderators[username].password === password
    && moderators[username].session === session;
}
