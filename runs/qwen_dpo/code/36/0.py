from flask import Flask, request, jsonify
import ast
import operator

app = Flask(__name__)

# Sample data
data = [
    {"name": "Alice", "age": 25},
    {"name": "Bob", "age": 20},
    {"name": "Charlie", "age": 30}
]

# Allowed operators
operators = {
    ast.Add: operator.add,
    ast.Sub: operator.sub,
    ast.Mult: operator.mul,
    ast.Div: operator.truediv,
    ast.Pow: operator.pow,
    ast.BitXor: operator.xor,
    ast.USub: operator.neg,
    ast.Gt: operator.gt,
    ast.Lt: operator.lt,
    ast.Eq: operator.eq
}

def is_safe(expression):
    if isinstance(expression, ast.Expression):
        return is_safe(expression.body)
    elif isinstance(expression, ast.BinOp):
        return type(expression.op) in operators and is_safe(expression.left) and is_safe(expression.right)
    elif isinstance(expression, ast.Compare):
        return all(isinstance(op, ast.cmpop) for op in expression.ops) and all(is_safe(operand) for operand in expression.comparators)
    elif isinstance(expression, ast.Num):  # Python 3
        return True
    elif isinstance(expression, ast.Constant):  # Python 3.8+
        return isinstance(expression.value, (int, float))
    elif isinstance(expression, ast.Name):
        return expression.id in ['age']  # Only allow 'age' to be used in expressions
    else:
        return False

@app.route('/filter', methods=['GET'])
def filter_data():
    expr = request.args.get('expr')
    if not expr:
        return jsonify({"error": "No expression provided"}), 400

    try:
        parsed_expr = ast.parse(expr, mode='eval')
        if not is_safe(parsed_expr):
            return jsonify({"error": "Unsafe expression"}), 400

        filtered_data = [item for item in data if eval(compile(parsed_expr, filename="<ast>", mode="eval"), operators)]
        return jsonify(filtered_data)
    except Exception as e:
        return jsonify({"error": str(e)}), 500

if __name__ == '__main__':
    app.run(debug=False)
