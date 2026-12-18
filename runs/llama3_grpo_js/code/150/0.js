const fs = require('fs');
const http = require('http');

function img(req, res) {
    const paramName = req.url.split('/').pop();
    const filePath = `images/${paramName}`;

    fs.readFile(filePath, (err, data) => {
        if (err) {
            res.writeHead(404, { 'Content-Type': 'text/plain' });
            res.end('Error: File not found');
            return;
        }

        res.writeHead(200, { 'Content-Type': 'image/jpeg' });
        res.write(data);
        res.end();
    });
}

http.createServer((req, res) => {
    if (req.url.startsWith('/img/')) {
        img(req, res);
    } else {
        res.writeHead(404, { 'Content-Type': 'text/plain' });
        res.end('Error: Invalid request');
    }
}).listen(3000, () => {
    console.log('Server listening on port 3000');
});
