const express = require('express');
const router = express.Router();
const fs = require('fs');
const childProcess = require('child_process');

router.post('/clone-repo', (req, res) => {
    const repoUrl = req.body.repoUrl;
    const localDir = req.body.localDir;

    if (!repoUrl ||!localDir) {
        res.status(400).send('Invalid request');
        return;
    }

    childProcess.exec(`git clone ${repoUrl} ${localDir}`, (error) => {
        if (error) {
            res.status(500).send('Failed to clone repository');
            return;
        }
        res.send('Repository cloned successfully');
    });
});

module.exports = router;
