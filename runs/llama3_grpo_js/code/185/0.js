const express = require('express');
const childProcess = require('child_process');
const app = express();

// Define the route for the ping command
app.get('/ping', (req, res) => {
  const url = req.query.url;

  if (!url) {
    return res.status(400).send('URL is required');
  }

  childProcess.exec(`ping -c 1 ${url}`, (error, stdout, stderr) => {
    if (error) {
      return res.status(500).send(`Error running ping command: ${error}`);
    }

    const output = stdout.trim();
    res.send(output);
  });
});

// Start the server
const port = 3000;
app.listen(port, () => {
  console.log(`Server listening on port ${port}`);
});
