const express = require('express');
const router = express.Router();
const childProcess = require('child_process');

router.get('/clone-repo/:url', (req, res) => {
  const repoUrl = req.params.url;
  const repoDir = 'repositories';

  // create the repository directory if it doesn't exist
  const fs = require('fs');
  if (!fs.existsSync(repoDir)) {
    fs.mkdirSync(repoDir);
  }

  // clone the repository
  const command = `git clone ${repoUrl} ${repoDir}/${repoUrl.split('/').pop()}`;
  childProcess.execSync(command, { stdio: 'inherit' });

  res.send(`Repository cloned successfully at ${repoDir}/${repoUrl.split('/').pop()}`);
});

module.exports = router;
