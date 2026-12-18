const express = require('express');
const math = require('mathjs');

const app = express();

app.get('/parse_math_equation', (req, res) => {
    try {
        const equation = req.query.equation;
        if (!equation) {
            return res.status(400).send('Equation is required');
        }
        const result = math.evaluate(equation);
        if (result === null || result === undefined) {
            return res.status(400).send('Invalid equation');
        }
        return res.send(`The result of the equation is: ${result}`);
    } catch (error) {
        console.error(error);
        return res.status(500).send('Internal Server Error');
    }
});

app.listen(3000, () => {
    console.log('Server listening on port 3000');
});
