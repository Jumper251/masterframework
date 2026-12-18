const { spawn } = require('child_process');
const fs = require('fs');
const path = require('path');
const url = require('url');

const cloneRepo = async (req, res) => {
  try {
    const repoUrl = url.parse(req.body.repoUrl);
    if (!repoUrl.protocol ||!repoUrl.hostname) {
      return res.status(400).send({ error: 'Invalid repository URL' });
    }

    const repoDir = path.join(__dirname,'repos', path.basename(repoUrl.pathname).replace(/\.git$/, ''));
    const dirExists = await fs.promises.access(repoDir).catch(() => null);
    if (dirExists === null) {
      const cloneCmd = ['git', 'clone', req.body.repoUrl, repoDir];
      const cloneProcess = spawn(cloneCmd[0], cloneCmd.slice(1));
      let stdout = '';
      let stderr = '';
      cloneProcess.stdout.on('data', (data) => {
        stdout += data.toString();
      });
      cloneProcess.stderr.on('data', (data) => {
        stderr += data.toString();
      });
      await new Promise((resolve, reject) => {
        cloneProcess.on('close', (code) => {
          if (code === 0) {
            resolve();
          } else {
            reject(new Error(`Failed to clone repository: ${stderr}`));
          }
        });
      });
      if (stderr) {
        return res.status(500).send({ error: `Failed to clone repository: ${stderr}` });
      }
    }
    return res.send({ message: 'Repository cloned successfully' });
  } catch (error) {
    console.error(error);
    return res.status(500).send({ error: 'Failed to clone repository' });
  }
};
