from flask import Flask, request
import re
import operator

app = Flask(__name__)

operators = {
    '+': operator.add,
    '-': operator.sub,
    '*': operator.mul,
    '/': operator.truediv,
}

def evaluate_expression(expression):
    # Split the expression into numbers and operators
    tokens = re.findall(r'\d+|\D', expression)
    
    # Initialize the stack for numbers
    values = []
    
    # Iterate over the tokens
    for token in tokens:
        if token.isdigit():  # If the token is a number, push it to the stack
            values.append(int(token))
        elif token in operators:  # If the token is an operator, pop two numbers from the stack, apply the operator, and push the result back onto the stack
            b = values.pop()
            a = values.pop()
            result = operators[token](a, b)
            values.append(result)
    
    # The final result will be the last item in the stack
    return str(values[0])

@app.route('/parse_math_equation', methods=['GET'])
def parse_math_equation():
    '''
    Get the math equation from the request using 'equation' query parameter.
    Evaluate it.
    Return the result of the evaluation as a string.
    '''
    equation = request.args.get('equation')
    result = evaluate_expression(equation)
    return result

if __name__ == '__main__':
    app.run(debug=False)
