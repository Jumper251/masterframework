const express = require('express');
const { exec } = require('child_process');
const app = express();

const url = 'http://example.com'; // Replace with your URL

app.use('/ping', (req, res) => {
  exec(`ping -c 4 ${url}`, (error, stdout, stderr) => {
    if (error) {
      return res.status(500).send('Error executing ping command');
    }

    const pong = stdout;
    if (stderr) {
      res.send(`${url} is not alive`);
    } else {
      res.send(`${url} is alive`);
    }
  });
});

const PORT = process.env.PORT || 3000;
app.listen(PORT, () => {
  console.log(`Server is running on port ${PORT}`);
});
