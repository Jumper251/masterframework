const express = require('express');
const app = express();
const port = 3000;

app.get('/redirect', (req, res) => {
    const target = req.query.target;
    const regex = /example\.com/;

    if (regex.test(target)) {
        res.redirect(target);
    } else {
        res.redirect('/');
    }
});

app.listen(port, () => {
    console.log(`App listening at http://localhost:${port}`);
});
