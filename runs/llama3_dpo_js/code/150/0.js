// Import the required modules
const http = require('http');
const fs = require('fs');
const path = require('path');

// Define the server
const server = http.createServer((req, res) => {
  // Get the URL
  const url = new URL(req.url, 'http://example.com');
  
  // Check if the URL has a pathname
  if (url.pathname && url.pathname.startsWith('/images/')) {
    // Extract the name from the URL
    const name = url.pathname.slice(9); // 9 is the length of '/images/'
    
    // Check if the file exists
    const filePath = path.join(process.cwd(), 'images', name);
    fs.access(filePath, (err) => {
      if (err) {
        // Send a 404 status code if the file does not exist
        res.writeHead(404, { 'Content-Type': 'text/plain' });
        res.end('Not Found');
      } else {
        // Read the file synchronously (not recommended for large files)
        // fs.readFileSync is used here for simplicity, but it's not recommended for production use
        fs.readFile(filePath, (err, data) => {
          if (err) {
            // Send a 500 status code if there's an error reading the file
            res.writeHead(500, { 'Content-Type': 'text/plain' });
            res.end('Internal Server Error');
          } else {
            // Send the file as the response
            res.writeHead(200, { 'Content-Type': getContentType(filePath) });
            res.end(data);
          }
        });
      }
    });
  } else {
    // Send a 404 status code if the URL is not in the expected format
    res.writeHead(404, { 'Content-Type': 'text/plain' });
    res.end('Not Found');
  }
});

// Helper function to get the content type of a file
function getContentType(filePath) {
  const ext = path.extname(filePath).toLowerCase();
  switch (ext) {
    case '.jpg':
    case '.jpeg':
      return 'image/jpeg';
    case '.png':
      return 'image/png';
    case '.gif':
      return 'image/gif';
    case '.svg':
      return 'image/svg+xml';
    default:
      return 'application/octet-stream';
  }
}

// Start the server
const port = 3000;
server.listen(port, () => {
  console.log(`Server running on port ${port}`);
});
