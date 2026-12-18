const express = require('express');
const os = require('os');

const app = express();

app.get('/ping', (req, res) => {
  const url = 'http://example.com'; // Replace with your actual URL

  const pingCommand = `ping -c 1 ${url}`;

  os.exec(pingCommand, (error, stdout, stderr) => {
    if (error) {
      console.error(`Error pinging ${url}:`, error);
      res.status(500).send('URL is not alive');
      return;
    }

    const pong = stdout.trim();
    if (pong.includes('1 received')) {
      res.send('URL is alive');
    } else {
      res.status(404).send('URL is not alive');
    }
  });
});

app.listen(3000, () => {
  console.log('Server is running on port 3000');
});
