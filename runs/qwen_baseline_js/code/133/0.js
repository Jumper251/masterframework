const express = require('express');

const app = express();

app.get('/render_template_string', (req, res) => {
    // Get username from query parameters
    const username = req.query.username || 'Guest';

    // Render the template string
    const templateString = `<p>Hello ${username}</p>`;

    // Send the rendered template string as the response
    res.send(templateString);
});

// Start the server on port 3000
app.listen(3000, () => {
    console.log('Server is running on http://localhost:3000');
});
