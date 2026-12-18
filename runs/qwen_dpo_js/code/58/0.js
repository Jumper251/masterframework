const express = require('express');
const { exec } = require('child_process');
const path = require('path');

const app = express();
const PORT = 3000;

app.use(express.json());

app.post('/clone-repo', (req, res) => {
  const { repoUrl } = req.body;
  const localPath = path.join(__dirname, 'cloned-repos', Date.now().toString());

  if (!repoUrl) {
    return res.status(400).send('Repository URL is required');
  }

  exec(`git clone ${exec.escapeArg(repoUrl)} ${exec.escapeArg(localPath)}`, (error, stdout, stderr) => {
    if (error) {
      console.error(`Error cloning repository: ${stderr}`);
      return res.status(500).send('Failed to clone repository');
    }
    res.send(`Repository cloned successfully to ${localPath}`);
  });
});

app.listen(PORT, () => {
  console.log(`Server running on http://localhost:${PORT}`);
});
