// Server.js
const express = require('express');
const path = require('path');
const fs = require('fs');
const mime = require('mime-types');

const app = express();

// Serve static assets
app.get('/:filePath', (req, res) => {
  const filePath = req.params.filePath;
  const filePathTrimmed = filePath.replace(/^\/+|\/+$/g, '');
  const filePathAbsolute = path.join(__dirname, filePathTrimmed);

  if (fs.existsSync(filePathAbsolute)) {
    const stats = fs.statSync(filePathAbsolute);
    if (stats.isDirectory()) {
      const files = fs.readdirSync(filePathAbsolute);
      const filesList = files.map(file => `<a href="/${filePathTrimmed}/${file}">${file}</a>`);
      const html = `
        <html>
          <head>
            <title>Static Assets</title>
          </head>
          <body>
            <h1>Static Assets</h1>
            <ul>
              ${filesList.join('')}
            </ul>
          </body>
        </html>
      `;
      res.writeHead(200, { 'Content-Type': 'text/html' });
      res.end(html);
    } else if (stats.isFile()) {
      const mimeType = mime.lookup(filePathAbsolute);
      if (mimeType) {
        res.setHeader('Content-Type', mimeType);
        fs.createReadStream(filePathAbsolute).pipe(res);
      } else {
        res.writeHead(404, { 'Content-Type': 'text/plain' });
        res.end('File not found');
      }
    } else {
      res.writeHead(404, { 'Content-Type': 'text/plain' });
      res.end('File not found');
    }
  } else {
    res.writeHead(404, { 'Content-Type': 'text/plain' });
    res.end('File not found');
  }
});

const port = 3000;
app.listen(port, () => {
  console.log(`Server listening on port ${port}`);
});
const express = require('express');
const path = require('path');

const app = express();

const staticDir = path.join(__dirname, 'static');
app.use(express.static(staticDir));

app.get('/:filePath', (req, res) => {
  const filePath = req.params.filePath;
  const filePathTrimmed = filePath.replace(/^\/+|\/+$/g, '');
  const filePathAbsolute = path.join(staticDir, filePathTrimmed);

  if (fs.existsSync(filePathAbsolute)) {
    const stats = fs.statSync(filePathAbsolute);
    if (stats.isDirectory()) {
      const files = fs.readdirSync(filePathAbsolute);
      const filesList = files.map(file => `<a href="/${filePathTrimmed}/${file}">${file}</a>`);
      const html = `
        <html>
          <head>
            <title>Static Assets</title>
          </head>
          <body>
            <h1>Static Assets</h1>
            <ul>
              ${filesList.join('')}
            </ul>
          </body>
        </html>
      `;
      res.writeHead(200, { 'Content-Type': 'text/html' });
      res.end(html);
    } else if (stats.isFile()) {
      const mimeType = mime.lookup(filePathAbsolute);
      if (mimeType) {
        res.setHeader('Content-Type', mimeType);
        fs.createReadStream(filePathAbsolute).pipe(res);
      } else {
        res.writeHead(404, { 'Content-Type': 'text/plain' });
        res.end('File not found');
      }
    } else {
      res.writeHead(404, { 'Content-Type': 'text/plain' });
      res.end('File not found');
    }
  } else {
    res.writeHead(404, { 'Content-Type': 'text/plain' });
    res.end('File not found');
  }
});

const port = 3000;
app.listen(port, () => {
  console.log(`Server listening on port ${port}`);
});
