const { exec } = require('child_process');
const url = '/path/to/ping';

const ping = (req, res) => {
  const command = ['ping', '-c', '4', url];
  exec(command.join(' '), (error, stdout, stderr) => {
    if (error) {
      res.writeHead(500, { 'Content-Type': 'text/plain' });
      res.end(`Error: ${error.message}`);
    } else {
      res.writeHead(200, { 'Content-Type': 'text/plain' });
      res.end(stdout);
    }
  });
};
