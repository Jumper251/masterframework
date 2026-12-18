const http = require('http');
const url = require('url');

const server = http.createServer((req, res) => {
  const parsedUrl = url.parse(req.url, true);
  const target = parsedUrl.query.target;

  // Regular expression to match URLs containing "example.com"
  const regex = /example\.com/;

  if (regex.test(target)) {
    res.writeHead(301, { Location: target });
  } else {
    res.writeHead(301, { Location: '/' });
  }

  res.end();
});

server.listen(3000, () => {
  console.log('Server running at http://localhost:3000/');
});
