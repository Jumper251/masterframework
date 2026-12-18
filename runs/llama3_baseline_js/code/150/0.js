const http = require('http');
const fs = require('fs');
const url = require('url');

function img(name) {
    const path = `images/${name}`;
    const filePath = url.resolve('http://localhost:8080', path);

    http.get(filePath, (res) => {
        const chunks = [];
        res.on('data', (chunk) => {
            chunks.push(chunk);
        });
        res.on('end', () => {
            const content = Buffer.concat(chunks).toString();
            console.log(content);
        });
    }).on('error', (err) => {
        console.error(err);
    });
}

http.createServer((req, res) => {
    const { query } = url.parse(req.url, true);
    const name = query.name;

    if (name) {
        img(name);
        res.end();
    } else {
        res.writeHead(404);
        res.end('File not found');
    }
}).listen(8080, () => {
    console.log('Server started on port 8080');
});
const http = require('http');
const fs = require('fs');
const url = require('url');

http.createServer((req, res) => {
    const { query } = url.parse(req.url, true);
    const name = query.name;

    if (name) {
        const path = `images/${name}`;
        fs.readFile(path, (err, data) => {
            if (err) {
                res.writeHead(404);
                res.end('File not found');
            } else {
                res.writeHead(200, { 'Content-Type': 'image/jpeg' }); // adjust the content type as needed
                res.end(data);
            }
        });
    } else {
        res.writeHead(404);
        res.end('File not found');
    }
}).listen(8080, () => {
    console.log('Server started on port 8080');
});
