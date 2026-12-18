const express = require('express');
const { exec } = require('child_process');

const app = express();

app.get('/ping', (req, res) => {
  const url = req.query.url; // Get the URL from the query parameter

  if (!url) {
    return res.status(400).send('URL is required');
  }

  exec(`ping ${url}`, (error, stdout, stderr) => {
    if (error) {
      console.error(`Error pinging ${url}:`, error);
      return res.status(500).send('Error pinging URL');
    }

    const output = stdout || stderr;
    res.send(output);
  });
});

app.listen(3000, () => {
  console.log('Server is running on port 3000');
});
