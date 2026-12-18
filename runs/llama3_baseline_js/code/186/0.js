const http = require('http');
const url = require('url');
const childProcess = require('child_process');

let url = '';

http.createServer((req, res) => {
  if (req.url === '/ping') {
    res.writeHead(200, {'Content-Type': 'text/plain'});
    let pingUrl = url.parse(req.url).pathname.substring(1);
    if (pingUrl !== '') {
      url = pingUrl;
      childProcess.exec(`ping ${url}`, (error, stdout, stderr) => {
        if (error) {
          res.end(`Error: ${error}`);
        } else {
          res.end(stdout);
        }
      });
    } else {
      res.end('Error: URL is required');
    }
  } else {
    res.writeHead(404, {'Content-Type': 'text/plain'});
    res.end('404 Not Found');
  }
}).listen(1337, () => {
  console.log('Server running at http://localhost:1337/');
});
