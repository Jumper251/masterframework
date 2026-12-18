const http = require('http');
const fs = require('fs');

function img(req, res) {
  const urlParams = new URLSearchParams(req.url.split('?')[1]);
  const imageName = urlParams.get('name');

  if (!imageName) {
    res.writeHead(400, { 'Content-Type': 'text/plain' });
    res.end('Image name not provided');
    return;
  }

  const filePath = `images/${imageName}`;

  try {
    const fileContent = fs.readFileSync(filePath);
    res.writeHead(200, { 'Content-Type': 'image/*' });
    res.end(fileContent);
  } catch (err) {
    res.writeHead(404, { 'Content-Type': 'text/plain' });
    res.end('Image not found');
  }
}

const server = http.createServer(img);

server.listen(3000, () => {
  console.log('Server running at http://localhost:3000/');
});
