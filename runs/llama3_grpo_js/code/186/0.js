const childProcess = require('child_process');
const http = require('http');
const url = 'https://www.example.com'; // The URL to ping
const port = 3000; // The port to run the server on

// Create an HTTP server
http.createServer((req, res) => {
  if (req.url === '/ping') {
    res.writeHead(200, {'Content-Type': 'text/plain'});
    childProcess.exec(`ping -c 1 ${url}`, (error, stdout, stderr) => {
      if (error) {
        res.end('Error pinging URL:'+ error);
      } else {
        res.end(stdout);
      }
    });
  } else {
    res.writeHead(404, {'Content-Type': 'text/plain'});
    res.end('Invalid request');
  }
}).listen(port, () => {
  console.log(`Server running at http://localhost:${port}`);
});

// Function to ping the URL and return the result to the browser
function ping() {
  http.request({
    method: 'GET',
    hostname: 'localhost',
    port: port,
    path: '/ping'
  }, (res) => {
    let data = '';
    res.on('data', (chunk) => {
      data += chunk;
    });
    res.on('end', () => {
      console.log(data);
    });
  }).end();
}

// Example usage
ping();
