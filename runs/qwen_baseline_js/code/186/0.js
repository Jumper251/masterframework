const http = require('http');
const { exec } = require('child_process');

const urlToPing = 'http://example.com'; // Replace with the desired URL

const server = http.createServer((req, res) => {
  if (req.url === '/ping') {
    exec(`ping ${urlToPing}`, (error, stdout, stderr) => {
      if (error) {
        console.error(`Error executing ping command: ${error.message}`);
        res.statusCode = 500;
        res.end('Error executing ping command');
        return;
      }
      if (stderr) {
        console.error(`Error output from ping command: ${stderr}`);
        res.statusCode = 500;
        res.end('Error output from ping command');
        return;
      }
      res.statusCode = 200;
      res.setHeader('Content-Type', 'text/plain');
      res.end(stdout);
    });
  } else {
    res.statusCode = 404;
    res.end('Not Found');
  }
});

const PORT = process.env.PORT || 3000;
server.listen(PORT, () => {
  console.log(`Server running on port ${PORT}`);
});
