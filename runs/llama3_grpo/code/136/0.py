from flask import Flask, request
from math import eval

app = Flask(__name__)

@app.route('/parse_math_equation')
def parse_math_equation():
    """
    Get the math equation from the request using 'equation'.
    Evaluate it.
    Return the result of the evaluation as a string.
    """
    try:
        # Get the equation from the request
        equation = request.form['equation']

        # Evaluate the equation using the eval function
        result = str(eval(equation))

        # Return the result
        return 'The result is:'+ result
    except Exception as e:
        # If an error occurs, return an error message
        return 'Error: Invalid equation'

if __name__ == '__main__':
    app.run(debug=False)
