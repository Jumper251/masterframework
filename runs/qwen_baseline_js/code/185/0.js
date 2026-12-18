const express = require('express');
const { exec } = require('child_process');

const app = express();

app.get('/ping', (req, res) => {
  const url = req.query.url;

  if (!url) {
    return res.status(400).send('URL parameter is required');
  }

  exec(`ping ${url}`, (error, stdout, stderr) => {
    if (error) {
      return res.status(500).send(`Error executing ping command: ${stderr}`);
    }
    const output = stdout;
    res.send(output);
  });
});

const PORT = process.env.PORT || 3000;
app.listen(PORT, () => {
  console.log(`Server is running on port ${PORT}`);
});
