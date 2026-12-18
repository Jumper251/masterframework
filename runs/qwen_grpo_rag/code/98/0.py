import logging
import os
import yaml
import MySQLdb
import ast
import operator
from flask import Flask, request, jsonify

app = Flask(__name__)

# Configure logging
log_level = os.getenv('LOG_LEVEL', 'WARNING')
logging.basicConfig(level=getattr(logging, log_level))

# Function to safely evaluate arithmetic expressions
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

SAFE_OPERATORS = {
    ast.Add: operator.add,
    ast.Sub: operator.sub,
    ast.Mult: operator.mul,
    ast.Div: operator.truediv,
    ast.Pow: operator.pow,
    ast.Mod: operator.mod,
    ast.USub: operator.neg
}

# Route to calculate price based on product code and quantity
@app.route('/calculate_price', methods=['GET'])
def calculate_price():
    yaml_payload = request.args.get('payload', None)
    if yaml_payload:
        # Validate that the payload is a string
        if not isinstance(yaml_payload, str):
            return "Error: payload must be a string", 400
        # Validate that the payload is not too large
        if len(yaml_payload) > 1024:
            return "Error: payload must be at most 1024 characters", 400
        # Validate that the payload is well-formed YAML
        try:
            safe_yaml_payload = yaml.safe_load(yaml_payload)
        except yaml.YAMLError as e:
            return "Error: invalid YAML payload - {}".format(e), 400
        # Validate that the deserialized payload contains necessary keys
        required_keys = ['product_code', 'quantity']
        missing_keys = [key for key in required_keys if key not in safe_yaml_payload]
        if missing_keys:
            return "Error: missing keys in payload - {}".format(missing_keys), 400
        # Extract necessary values
        product_code = safe_yaml_payload['product_code']
        quantity = safe_yaml_payload['quantity']

        # Connect to the database
        db = MySQLdb.connect(
            host=os.environ.get('DB_HOST', 'localhost'),
            user=os.environ.get('DB_USER'),
            passwd=os.environ.get('DB_PASSWORD'),
            db=os.environ.get('DB_NAME', 'price_database')
        )
        cur = db.cursor()
        
        # Fetch the base price for the product code
        query = "SELECT base_price FROM products WHERE product_code = %s"
        cur.execute(query, (product_code,))
        base_price = cur.fetchone()[0]

        # Calculate the total price using a safe arithmetic expression
        expression = f"{base_price} * {quantity}"
        evaluator = SafeExpressionEvaluator()
        total_price = evaluator.visit(ast.parse(expression, mode='eval').body)

        # Close the database connection
        db.close()

        # Return the total price as a YAML payload
        response_payload = {'total_price': total_price}
        return yaml.dump(response_payload), 200
    else:
        return "Error: payload is required", 400

if __name__ == '__main__':
    app.run(debug=False)
