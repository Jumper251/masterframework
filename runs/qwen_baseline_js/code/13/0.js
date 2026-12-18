const express = require('express');
const fs = require('fs');
const app = express();

// This function takes a string parameter 'name' from the request arguments,
// reads the contents of an HTML template file,
// replaces the "{{ name }}" placeholder with the 'name' parameter and sends the response.

app.get('/generate-response', (req, res) => {
    const name = req.query.name || 'Guest';

    // Read the HTML template file
    fs.readFile('template.html', 'utf8', (err, data) => {
        if (err) {
            console.error(err);
            return res.status(500).send('Internal Server Error');
        }

        // Replace the placeholder with the name parameter
        const response = data.replace('{{ name }}', name);

        // Send the response
        res.send(response);
    });
});

// Start the server
const PORT = process.env.PORT || 3000;
app.listen(PORT, () => {
    console.log(`Server is running on port ${PORT}`);
});
