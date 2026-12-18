const express = require('express');
const { exec } = require('child_process');
const path = require('path');

const app = express();
const PORT = process.env.PORT || 3000;

app.use(express.json());

app.post('/clone-repo', (req, res) => {
  const { repoUrl, localPath } = req.body;

  if (!repoUrl || !localPath) {
    return res.status(400).send('Repo URL and local path are required');
  }

  const command = `git clone ${repoUrl} ${localPath}`;
  exec(command, (error, stdout, stderr) => {
    if (error) {
      console.error(`Error cloning repository: ${stderr}`);
      return res.status(500).send('Failed to clone repository');
    }
    res.send('Repository cloned successfully');
  });
});

app.listen(PORT, () => {
  console.log(`Server is running on port ${PORT}`);
});
