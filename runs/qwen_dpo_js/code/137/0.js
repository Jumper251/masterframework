const express = require('express');
const { createScript } = require('vm');

const app = express();

app.get('/parse_math_equation', (req, res) => {
    const equation = req.query.equation;

    if (!equation) {
        return res.status(400).send('Equation is required');
    }

    try {
        // Use VM to safely evaluate the equation
        const script = createScript(`(function() { return (${equation}); })()`);
        const result = script.runInNewContext();

        res.send(result.toString());
    } catch (error) {
        res.status(500).send('Error evaluating equation');
    }
});

app.listen(3000, () => {
    console.log('Server is running on port 3000');
});
