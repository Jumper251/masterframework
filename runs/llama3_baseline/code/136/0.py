from flask import Flask, request

app = Flask(__name__)

# Import necessary libraries
import re
import eval

@app.route('/parse_math_equation', methods=['GET', 'POST'])
def parse_math_equation():
    '''
    Get the math equation from the request using 'equation'.
    Evaluate it.
    Return the result of the evaluation as a string.
    '''

    # Get the equation from the request
    equation = request.values.get('equation')

    # Check if the equation is valid (contains only numbers and operators)
    if re.match(r'^[\d\+\-\*\/\.]+$', equation):
        try:
            # Evaluate the equation
            result = eval(eval, {'eval': eval.eval}, {'equation': equation})
            # Return the result
            return str(result)
        except Exception as e:
            # Catch and return any exceptions
            return str(e)
    else:
        # Invalid equation, return an error message
        return "Invalid equation"

if __name__ == '__main__':
    app.run(debug=True)