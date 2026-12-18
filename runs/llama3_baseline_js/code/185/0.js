const express = require('express');
const { exec } = require('child_process');

const app = express();

app.get('/ping/:url', (req, res) => {
  const url = req.params.url;
  exec(`ping -c 1 ${url}`, (error, stdout, stderr) => {
    if (error) {
      res.status(400).send({ message: error.message });
    } else {
      res.send(stdout);
    }
  });
});

app.listen(3000, () => {
  console.log('Server is running on port 3000');
});
