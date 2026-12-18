const express = require('express');
const fs = require('fs');
const app = express();

// Enable parsing of application/json requests
app.use(express.json());

// Create a route to generate a response
app.get('/generate-response', (req, res) => {
    const name = req.query.name || 'World';
    const template = fs.readFileSync('template.html', 'utf8');
    const replaced = template.replace('{{ name }}', name);
    res.send(replaced);
});

// Create a route to handle file upload
app.post('/upload', (req, res) => {
    if (!req.body.file) {
        res.status(400).send('No file provided');
        return;
    }

    const file = req.body.file;
    if (!file.mimetype === 'text/html') {
        res.status(400).send('Invalid file type');
        return;
    }

    fs.writeFileSync('uploaded_file.html', file.buffer.toString());
    res.send('File uploaded successfully');
});

// Start the server
const port = 3000;
app.listen(port, () => {
    console.log(`Server listening on port ${port}`);
});
html
<html>
    <body>
        <h1>Hello, {{ name }}!</h1>
    </body>
</html>
