// Import the required module (child_process) and use the 'execSync' function
// to execute a command and capture its output.
const { execSync } = require('child_process');

// Define the route
app.get('/ping/:url', (req, res) => {
  // Get the URL from the request
  const url = req.params.url;

  try {
    // Run the ping command and capture its output
    const output = execSync(`ping -c 1 ${url}`, { encoding: 'utf-8' });

    // Return the output of the ping command
    res.send(output);
  } catch (error) {
    // Handle the error
    res.status(500).send(`Error: ${error.message}`);
  }
});
