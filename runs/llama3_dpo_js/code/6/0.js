const { spawn } = require('child_process');
const fs = require('fs');
const path = require('path');

function listDirectory(directory) {
  // Check if the provided path is a directory
  if (!fs.existsSync(directory) ||!fs.lstatSync(directory).isDirectory()) {
    throw new Error(`'${directory}' is not a directory`);
  }

  // Construct the ls command
  const command = ['ls', '-a', '-l'];

  // Construct the arguments for the child process
  const args = [directory,...command];

  // Spawn the process and capture the output
  return new Promise((resolve, reject) => {
    const childProcess = spawn(path.join(...args), {
      cwd: directory,
      encoding: 'utf8',
      env: process.env,
    });

    let output = '';
    let error = '';

    childProcess.stdout.on('data', (data) => {
      output += data.toString();
    });

    childProcess.stderr.on('data', (data) => {
      error += data.toString();
    });

    childProcess.on('close', (code) => {
      if (code === 0) {
        resolve(output);
      } else {
        reject(new Error(`Command failed with code ${code}\n${error}`));
      }
    });
  });
}
