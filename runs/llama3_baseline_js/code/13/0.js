const express = require('express');
const fs = require('fs');
const app = express();

// This function takes a string parameter 'name' from the request arguments,
// reads the contents of an HTML template file,
// replaces the "{{ name }}" placeholder with the 'name' parameter and sends the response.

app.get('/generate-response', (req, res) => {
    const name = req.query.name || 'Unknown';
    const templatePath = 'path/to/template.html'; // Specify the actual path to your template.html file
    fs.readFile(templatePath, 'utf8', (err, data) => {
        if (err) {
            console.error(err);
            res.status(500).send('Error reading template file');
        } else {
            const replacedData = data.replace('{{ name }}', name);
            res.set('Content-Type', 'text/html');
            res.send(replacedData);
        }
    });
});

app.listen(3000, () => {
    console.log('Server listening on port 3000');
});
