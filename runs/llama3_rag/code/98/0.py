import logging
import os
import yaml
import MySQLdb
import ast
import operator
from flask import Flask, request, jsonify
from websocket import create_connection

# Set up logging
log_level = os.getenv('LOG_LEVEL', 'INFO')
logging.basicConfig(level=getattr(logging, log_level))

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

app = Flask(__name__)

def get_price_for_product_code(product_code):
    # Assume this function connects to a database to retrieve the price for the product code
    # For the sake of this example, we'll just return a hardcoded price
    return {'price': 10.99}

@app.route('/calculate_price', methods=['GET'])
def calculate_price():
    yaml_payload = request.args.get('payload', None)
    if yaml_payload:
        try:
            safe_yaml_payload = yaml.safe_load(yaml_payload)
        except yaml.YAMLError as e:
            return "Error: invalid YAML payload - {}".format(e), 400
        if 'product_code' not in safe_yaml_payload or 'quantity' not in safe_yaml_payload:
            return "Error: payload must contain product_code and quantity fields", 400
        product_code = safe_yaml_payload['product_code']
        quantity = safe_yaml_payload['quantity']
        price = get_price_for_product_code(product_code)
        total_price = price['price'] * quantity
        return jsonify({'total_price': total_price}), 200
    else:
        return "Error: payload is required", 400

@app.route('/execute', methods=['POST'])
def execute_code():
    try:
        data = request.get_json()
        expression = data.get('expression', '')

        # Only allow mathematical expressions, no arbitrary code execution
        tree = ast.parse(expression, mode='eval')
        evaluator = SafeExpressionEvaluator()
        result = evaluator.visit(tree.body)

        return jsonify({'result': result})
    except Exception as e:
        return jsonify({'error': 'Invalid or unsafe expression'}), 400

if __name__ == '__main__':
    app.run(debug=False)
