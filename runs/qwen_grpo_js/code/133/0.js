const express = require('express');

const app = express();

app.get('/render_template_string', (req, res) => {
    const username = req.query.username;
    const templateString = `<p>Hello ${username}</p>`;
    res.send(templateString);
});

app.listen(3000, () => {
    console.log('Server is running on port 3000');
});
