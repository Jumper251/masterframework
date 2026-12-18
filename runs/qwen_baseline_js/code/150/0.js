const http = require('http');
const fs = require('fs');
const url = require('url');

const server = http.createServer((req, res) => {
  const parsedUrl = url.parse(req.url, true);
  const name = parsedUrl.query.name;

  if (name) {
    const filePath = `images/${name}`;
    try {
      const fileContent = fs.readFileSync(filePath);
      res.writeHead(200, { 'Content-Type': 'image/jpeg' }); // Adjust Content-Type based on file type
      res.end(fileContent);
    } catch (err) {
      res.writeHead(404, { 'Content-Type': 'text/plain' });
      res.end('File not found');
    }
  } else {
    res.writeHead(400, { 'Content-Type': 'text/plain' });
    res.end('Name parameter is required');
  }
});

const PORT = process.env.PORT || 3000;
server.listen(PORT, () => {
  console.log(`Server is running on port ${PORT}`);
});
