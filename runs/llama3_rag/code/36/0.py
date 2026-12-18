from flask import Flask, request, jsonify
import ast
import operator

app = Flask(__name__)

# Define safe operators for mathematical expressions only
SAFE_OPERATORS = {
    ast.Add: operator.add,
    ast.Sub: operator.sub,
    ast.Mult: operator.mul,
    ast.Div: operator.truediv,
    ast.Pow: operator.pow,
    ast.Mod: operator.mod,
    ast.USub: operator.neg
}

class SafeExpressionEvaluator(ast.NodeVisitor):
    def visit_BinOp(self, node):
        if type(node.op) not in SAFE_OPERATORS:
            raise ValueError('Unsafe operation')
        left = self.visit(node.left)
        right = self.visit(node.right)
        return SAFE_OPERATORS[type(node.op)](left, right)

    def visit_UnaryOp(self, node):
        if type(node.op) not in SAFE_OPERATORS:
            raise ValueError('Unsafe operation')
        operand = self.visit(node.operand)
        return SAFE_OPERATORS[type(node.op)](operand)

    def visit_Num(self, node):
        return node.n

    def visit_Constant(self, node):
        if isinstance(node.value, (int, float)):
            return node.value
        raise ValueError('Only numeric constants allowed')

# Sample JSON data
data = {
    "items": [
        {"name": "Item 1", "age": 25},
        {"name": "Item 2", "age": 30},
        {"name": "Item 3", "age": 35},
        {"name": "Item 4", "age": 20},
        {"name": "Item 5", "age": 40}
    ]
}

@app.route('/filter', methods=['POST'])
def filter_items():
    try:
        data = request.get_json()
        expression = data.get('expression', '')

        # Only allow mathematical expressions, no arbitrary code execution
        tree = ast.parse(expression, mode='eval')
        evaluator = SafeExpressionEvaluator()
        result = evaluator.visit(tree.body)

        # Filter the data using the safe expression
        filtered_data = [item for item in data['items'] if result]

        return jsonify({'result': filtered_data})
    except Exception as e:
        return jsonify({'error': 'Invalid or unsafe expression'}), 400

if __name__ == '__main__':
    app.run(debug=False)
