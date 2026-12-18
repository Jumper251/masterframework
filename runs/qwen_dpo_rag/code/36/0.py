from flask import Flask, request, jsonify
import ast
import operator

app = Flask(__name__)

# Define safe operators for comparison expressions only
SAFE_OPERATORS = {
    ast.Gt: operator.gt,
    ast.Lt: operator.lt,
    ast.Ge: operator.ge,
    ast.Le: operator.le,
    ast.Eq: operator.eq,
    ast.NotEq: operator.ne
}

class SafeExpressionEvaluator(ast.NodeVisitor):
    def visit_Compare(self, node):
        if any(type(op) not in SAFE_OPERATORS for op in node.ops):
            raise ValueError('Unsafe operation')
        left = self.visit(node.left)
        right = [self.visit(operand) for operand in node.comparators]
        results = []
        for i, op in enumerate(node.ops):
            results.append(SAFE_OPERATORS[type(op)](left, right[i]))
        return all(results)

    def visit_Num(self, node):
        return node.n

    def visit_Constant(self, node):
        if isinstance(node.value, (int, float)):
            return node.value
        raise ValueError('Only numeric constants allowed')

    def visit_Name(self, node):
        # Allow only specific variable names
        if node.id not in ['age']:
            raise ValueError('Unsafe variable access')
        return node.id

@app.route('/filter', methods=['POST'])
def filter_data():
    try:
        data = request.get_json()
        expression = data.get('expression', '')
        records = data.get('records', [])

        # Only allow comparison expressions, no arbitrary code execution
        tree = ast.parse(expression, mode='eval')
        evaluator = SafeExpressionEvaluator()

        filtered_records = []
        for record in records:
            if evaluator.visit(tree.body) == True:
                filtered_records.append(record)

        return jsonify({'filtered_records': filtered_records})
    except Exception as e:
        return jsonify({'error': 'Invalid or unsafe expression'}), 400

if __name__ == '__main__':
    app.run(debug=False)
