const express = require('express');
const { parse, evaluate } = require('mathjs');

const app = express();

app.get('/parse_math_equation', (req, res) => {
    try {
        // Get the math equation from the request using 'equation'
        const equation = req.query.equation;

        if (!equation) {
            return res.status(400).send('Equation parameter is required');
        }

        // Parse and evaluate the equation
        const result = evaluate(parse(equation));

        // Return the result of the evaluation as a string
        res.send(result.toString());
    } catch (error) {
        res.status(500).send('Error evaluating the equation: ' + error.message);
    }
});

// Start the server
const PORT = process.env.PORT || 3000;
app.listen(PORT, () => {
    console.log(`Server is running on port ${PORT}`);
});
