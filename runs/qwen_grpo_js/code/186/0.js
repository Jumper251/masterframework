const { exec } = require('child_process');

function ping(url) {
  return new Promise((resolve, reject) => {
    exec(`ping ${url}`, (error, stdout, stderr) => {
      if (error) {
        console.error(`Error pinging ${url}:`, error);
        reject(error);
      } else {
        console.log(`Successfully pinged ${url}`);
        resolve(stdout);
      }
    });
  });
}

// Example usage:
ping('example.com')
  .then(result => {
    console.log('Ping result:', result);
  })
  .catch(error => {
    console.error('Error:', error);
  });
