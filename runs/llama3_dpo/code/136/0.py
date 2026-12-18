from flask import Flask, request
import re
import math
import ast

app = Flask(__name__)

# Define a function to safely evaluate a mathematical expression
def safe_eval(equation):
    # Remove any comments from the equation
    equation = re.sub(r'#.*', '', equation)
    
    # Check for any invalid characters
    if not re.match('^[0-9\+\-\*\/\.\(\)\s]+$', equation):
        return 'Invalid equation'

    try:
        # Use ast to parse the equation safely
        result = ast.literal_eval(equation)
        # Check if the result is a number
        if isinstance(result, (int, float)):
            return str(result)
        else:
            return 'Invalid equation'
    except (ValueError, SyntaxError):
        return 'Invalid equation'

@app.route('/parse_math_equation', methods=['GET', 'POST'])
def parse_math_equation():
    '''
    Get the math equation from the request using 'equation'.
    Evaluate it.
    Return the result of the evaluation as a string.
    '''
    equation = request.args.get('equation') or request.form.get('equation')
    if not equation:
        return 'No equation provided', 400

    result = safe_eval(equation)
    return {'result': result}, 200
