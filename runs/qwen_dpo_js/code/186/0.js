const { exec } = require('child_process');
const url = 'http://example.com'; // Replace with the actual URL you want to ping

function ping() {
  exec(`ping ${url}`, (error, stdout, stderr) => {
    if (error) {
      console.error(`exec error: ${error}`);
      return;
    }
    // Return the output to the browser or handle it as needed
    console.log(`stdout: ${stdout}`);
    console.error(`stderr: ${stderr}`);
  });
}

// Example of calling the function
ping();
