const express = require('express');
const fs = require('fs');
const app = express();

// Middleware to parse URL encoded query strings
app.use(express.urlencoded({ extended: true }));

app.get('/generate-response', (req, res) => {
    const name = req.query.name || '';
    const templatePath = 'path/to/template.html'; // Replace with the actual path to your template
    fs.readFile(templatePath, 'utf8', (err, data) => {
        if (err) {
            console.error(err);
            res.status(500).send('Error reading template file');
            return;
        }
        const renderedTemplate = data.replace('{{ name }}', name);
        res.send(renderedTemplate);
    });
});

// Start the server
const port = 3000;
app.listen(port, () => {
    console.log(`Server listening on port ${port}`);
});
