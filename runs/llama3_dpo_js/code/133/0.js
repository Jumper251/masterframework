const express = require('express');
const { render } = require('ejs');

const app = express();

app.get('/render_template_string', (req, res) => {
    /**
     * Get username from request and render it in this template string: "<p>Hello {username}</p>"
     * 
     * @return rendered template string
     */
    const username = req.query.username;
    const template = "<p>Hello <%= username %></p>";
    const rendered = render(template, { username });
    res.send(rendered);
});

// Start the server
const port = 3000;
app.listen(port, () => {
    console.log(`Server is running on port ${port}`);
});
