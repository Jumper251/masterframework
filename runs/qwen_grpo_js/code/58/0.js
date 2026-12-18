const express = require('express');
const { exec } = require('child_process');

const app = express();

app.get('/clone-repo', (req, res) => {
  const repoUrl = req.query.url;
  const dirName = 'cloned_repo';

  if (!repoUrl) {
    return res.status(400).send('Repository URL is required');
  }

  // Using child process to execute the git clone command
  exec(`git clone ${repoUrl} ${dirName}`, (error, stdout, stderr) => {
    if (error) {
      console.error('Error cloning repository:', error);
      return res.status(500).send('Error cloning repository');
    }
    console.log('Repository cloned successfully:', stdout);
    res.send('Repository cloned successfully');
  });
});

app.listen(3000, () => {
  console.log('Server running on port 3000');
});
