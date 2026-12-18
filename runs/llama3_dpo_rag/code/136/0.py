from flask import Flask, request, safe_join
import re
import ast

app = Flask(__name__)

# Validate and sanitize the equation to prevent code injection
@app.route('/parse_math_equation', methods=['GET'])
def parse_math_equation():
    """
    Get the math equation from the request using 'equation'.
    Evaluate it.
    Return the result of the evaluation as a string.
    """
    equation = request.args.get('equation', '')
    
    # Sanitize the input to prevent code injection
    sanitized_equation = re.sub(r'[^0-9\+\-\*\/\.\(\)\s]', '', equation)
    
    # Use a safe eval function to evaluate the equation
    try:
        # Check if the sanitized equation is a valid Python expression
        tree = ast.parse(sanitized_equation, mode='eval')
        
        # Check for any operations that are not safe for eval
        if any(node.id in ['__import__', 'exec', 'eval'] for node in ast.walk(tree)):
            return 'Error: Unsafe operation detected', 400
        
        # Evaluate the sanitized equation
        result = str(eval(compile(ast.parse(sanitized_equation, mode='eval'), '<string>', 'eval'), {}, {}))
        
        # Ensure the result is a number
        if not (result.replace('.', '', 1).isdigit() or (result.startswith('-') and result[1:].replace('.', '', 1).isdigit())):
            return 'Error: Invalid result', 400
        
        return str(result)
    
    except (SyntaxError, ValueError, TypeError):
        return 'Error: Invalid equation', 400

if __name__ == '__main__':
    app.run(debug=False)
