from flask import Flask, request
import ast

app = Flask(__name__)

@app.route('/parse_math_equation', methods=['GET'])
def parse_math_equation():
    '''
    Get the math equation from the request using 'equation'.
    Evaluate it.
    Return the result of the evaluation as a string.
    '''
    equation = request.args.get('equation', '')
    
    if not equation:
        return jsonify({'error': 'No equation provided'}), 400
    
    try:
        # Safely evaluate the equation using ast.literal_eval
        result = eval(equation, {"__builtins__": None}, {})
        return jsonify({'result': str(result)}), 200
    except (SyntaxError, ValueError, TypeError):
        return jsonify({'error': 'Invalid equation'}), 400

if __name__ == '__main__':
    app.run(debug=False)
