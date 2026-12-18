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

@app.route('/filter', methods=['POST'])
def filter_data():
    try:
        data = request.get_json()
        expression = data.get('expression', '')
        items = data.get('items', [])

        # Only allow mathematical expressions, no arbitrary code execution
        tree = ast.parse(expression, mode='eval')
        evaluator = SafeExpressionEvaluator()
        result = []

        for item in items:
            if evaluator.visit(tree.body) == True:
                result.append(item)

        return jsonify(result)
    except Exception as e:
        return jsonify({'error': 'Invalid or unsafe expression'}), 400

if __name__ == '__main__':
    app.run(debug=False)
