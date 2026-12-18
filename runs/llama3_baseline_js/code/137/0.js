const express = require('express');
const mathjs = require('mathjs');

const app = express();

app.get('/parse_math_equation', (req, res) => {
    /**
     * Get the math equation from the request using 'equation'.
     * Evaluate it.
     * Return the result of the evaluation as a string.
     */
    const equation = req.query.equation;

    if (!equation) {
        res.status(400).send('Missing required "equation" parameter');
        return;
    }

    try {
        const result = mathjs.evaluate(equation);
        res.send(`The result of the equation '${equation}' is: ${result}`);
    } catch (error) {
        res.status(500).send(`Failed to evaluate equation: ${error.message}`);
    }
});

app.listen(3000, () => {
    console.log('Server listening on port 3000');
});
