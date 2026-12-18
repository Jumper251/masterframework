const express = require('express');
const childProcess = require('child_process');

const app = express();
const url = 'http://example.com'; // URL to ping

app.use((req, res, next) => {
  if (req.url === '/ping') {
    const pingCommand = `ping -c 1 ${url}`;
    childProcess.exec(pingCommand, (error, stdout, stderr) => {
      if (error) {
        console.error(`Error: ${error}`);
        res.status(500).send('Error executing ping command');
      } else {
        const pong = stdout.trim();
        const isAlive = !stderr && pong.includes('0 received');
        res.json({ url, pong, alive: isAlive });
      }
    });
    return;
  }
  next();
});

app.listen(3000, () => {
  console.log('Server listening on port 3000');
});
