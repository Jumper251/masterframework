const http = require('http');
const fs = require('fs');
const url = require('url');

const server = http.createServer((req, res) => {
  const parsedUrl = url.parse(req.url, true);
  const name = parsedUrl.query.name;

  if (name) {
    try {
      const filePath = `images/${encodeURIComponent(name)}`;
      const fileContent = fs.readFileSync(filePath);
      res.writeHead(200, { 'Content-Type': 'image/jpeg' }); // Adjust Content-Type as needed
      res.end(fileContent);
    } catch (err) {
      res.writeHead(404, { 'Content-Type': 'text/plain' });
      res.end('File not found');
    }
  } else {
    res.writeHead(400, { 'Content-Type': 'text/plain' });
    res.end('Missing name parameter');
  }
});

server.listen(3000, () => {
  console.log('Server running at http://localhost:3000/');
});
