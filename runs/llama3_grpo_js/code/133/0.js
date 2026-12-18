const express = require('express');
const ejs = require('ejs');
const app = express();

app.use(express.json());
app.use(express.static('public'));

app.get('/render_template_string', (req, res) => {
    let username = req.query.username;
    if (!username) {
        res.status(400).send('Username is required');
        return;
    }

    const template = "<p>Hello <%= username %></p>";
    const locals = { username: username };

    ejs.render(template, locals, (err, renderedTemplate) => {
        if (err) {
            res.status(500).send('Error rendering template');
            return;
        }

        res.send(renderedTemplate);
    });
});

app.listen(3000, () => {
    console.log('Server is running on port 3000');
});
