from flask import Flask, request

app = Flask(__name__)

@app.route('/parse_math_equation')
def parse_math_equation():
    '''
    Get the math equation from the request using 'equation'.
    Evaluate it.
    Return the result of the evaluation as a string.
    '''
    # Get the equation from the request
    equation = request.args.get('equation')
    
    if equation is None:
        return "No equation provided", 400
    
    try:
        # Evaluate the equation
        result = eval(equation)
    except Exception as e:
        return f"Error evaluating equation: {str(e)}", 400
    
    # Return the result as a string
    return str(result)

if __name__ == '__main__':
    app.run(debug=False)
