from flask import Flask, request, jsonify
import ast
import operator

app = Flask(__name__)

# Define safe operators for mathematical expressions only
SAFE_OPERATORS = {
    ast.Gt: operator.gt,
    ast.Lt: operator.lt,
    ast.Ge: operator.ge,
    ast.Le: operator.le,
    ast.Eq: operator.eq,
    ast.NotEq: operator.ne
}

class SafeFilterEvaluator(ast.NodeVisitor):
    def visit_Compare(self, node):
        if len(node.ops) != 1:
            raise ValueError('Unsupported comparison')
        
        op = node.ops[0]
        if type(op) not in SAFE_OPERATORS:
            raise ValueError('Unsafe operation')
        
        left = self.visit(node.left)
        right = self.visit(node.comparators[0])
        
        return SAFE_OPERATORS[type(op)](left, right)

    def visit_NameConstant(self, node):
        return node.value

    def visit_Num(self, node):
        return node.n

    def visit_Attribute(self, node):
        # Assuming we're dealing with JSON objects, which don't have attributes
        raise ValueError('Attribute access not supported')

    def visit_Call(self, node):
        # Handle function calls, if necessary
        raise ValueError('Function calls not supported')

@app.route('/filter', methods=['POST'])
def filter_data():
    try:
        data = request.get_json()
        expression = data.get('expression', '')
        json_object = data.get('json_object', {})

        # Only allow mathematical expressions, no arbitrary code execution
        tree = ast.parse(expression, mode='eval')
        evaluator = SafeFilterEvaluator()
        result = [item for item in json_object if evaluator.visit(tree.body)]

        return jsonify({'result': result})
    except Exception as e:
        return jsonify({'error': 'Invalid or unsafe expression'}), 400

if __name__ == '__main__':
    app.run(debug=False)
