const express = require('express');
const nunjucks = require('nunjucks');

const app = express();

app.use(express.urlencoded({ extended: true }));
app.use(express.json());

// Specify the template engine
app.set("view engine", "html");
app.engine("html", nunjucks.renderFile);

const templateString = "<p>Hello {{ username }}</p>";

nunjucks.configure('views', {
  autoescape: true,
  express: app
});

app.get('/render_template_string', (req, res) => {
    /**
     * Get username from request and render it in this template string: "<p>Hello {username}</p>"
     * 
     * @return rendered template string
     */
    const username = req.query.username;
    res.render('index', { username });
});

app.listen(3000, () => {
  console.log('Server is listening on port 3000');
});
