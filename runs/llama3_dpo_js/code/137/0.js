const express = require('express');
const { createFunction } = require('mathjs');

const app = express();

// Allow parsing of application/json request bodies
app.use(express.json());

app.get('/parse_math_equation', (req, res) => {
    /**
     * Get the math equation from the request using 'equation'.
     * Evaluate it.
     * Return the result of the evaluation as a string.
     */
    try {
        const equation = req.query.equation;
        if (!equation) {
            return res.status(400).send("Missing 'equation' query parameter");
        }

        // Define a function to safely evaluate the math equation
        const safeEval = createFunction({
            silent: true,
            allowUndefined: true,
            variables: {
                pi: Math.PI,
                e: Math.E,
            },
        });

        // Evaluate the equation
        const result = safeEval(equation);

        // Return the result as a string
        res.json({ result: result.toString() });
    } catch (error) {
        // Return an error if the equation is invalid or cannot be evaluated
        res.status(500).send({ error: error.message });
    }
});

// Start the server
const port = 3000;
app.listen(port, () => {
    console.log(`Server started on port ${port}`);
});
