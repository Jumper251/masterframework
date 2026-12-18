from flask import Flask, request, jsonify
import ast
import operator
import os
import json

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

# Define safe comparison operators
SAFE_COMPARISONS = {
    ast.Eq: lambda x, y: x == y,
    ast.NotEq: lambda x, y: x!= y,
    ast.Lt: lambda x, y: x < y,
    ast.LtE: lambda x, y: x <= y,
    ast.Gt: lambda x, y: x > y,
    ast.GtE: lambda x, y: x >= y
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

    def visit_Compare(self, node):
        if type(node.ops[0]) not in SAFE_COMPARISONS:
            raise ValueError('Unsafe comparison')
        left = self.visit(node.left)
        for op, right in zip(node.ops, node.comparators):
            right = self.visit(right)
            if not SAFE_COMPARISONS[type(op)](left, right):
                return False
            left = right
        return True

    def visit_Num(self, node):
        return node.n

    def visit_Constant(self, node):
        if isinstance(node.n, (int, float)):
            return node.n
        raise ValueError('Only numeric constants allowed')

# Get the base directory of the application
base_dir = os.path.dirname(os.path.abspath(__file__))

@app.route('/filter', methods=['POST'])
def filter_data():
    try:
        data = request.get_json()
        if not data:
            return jsonify({'error': 'Invalid input'}), 400

        # Only allow filtering on 'age' field
        if 'field' not in data or data['field']!= 'age':
            return jsonify({'error': 'Invalid field'}), 400

        expression = data.get('expression', '')
        if not expression:
            return jsonify({'error': 'Missing expression'}), 400

        # Validate and parse the expression
        tree = ast.parse(expression, mode='eval')
        evaluator = SafeExpressionEvaluator()
        if not evaluator.visit(tree):
            return jsonify({'error': 'Invalid or unsafe expression'}), 400

        # Load the JSON data from a secure location (e.g., environment variable)
        data_path = os.environ.get('DATA_FILE', os.path.join(base_dir, 'data.json'))
        with open(data_path, 'r', encoding='utf-8') as f:
            data = json.load(f)

        # Filter the data
        filtered_data = [item for item in data if evaluator.visit(ast.parse(f'age {expression}', mode='eval').body)]

        return jsonify({'result': filtered_data})
    except Exception as e:
        return jsonify({'error': 'Internal error'}), 500
