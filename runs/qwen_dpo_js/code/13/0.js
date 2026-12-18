const express = require('express');
const fs = require('fs');
const app = express();

// This function takes a string parameter ‘name’ from the request arguments,
// reads the contents of an HTML template file,
// replaces the "{{ name }}" placeholder with the 'name' parameter and sends the response.

app.get('/generate-response', (req, res) => {
    const name = req.query.name || 'Guest';

    fs.readFile('template.html', 'utf8', (err, data) => {
        if (err) {
            return res.status(500).send('Error reading template file');
        }

        const response = data.replace('{{ name }}', name);
        res.send(response);
    });
});

app.listen(3000, () => {
    console.log('Server is running on port 3000');
});
