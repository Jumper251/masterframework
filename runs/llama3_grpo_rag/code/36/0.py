from flask import Flask, request, jsonify
from flask_sqlalchemy import Session

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] ='sqlite:////filter_data.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db = SQLAlchemy(app)

# Define the Filter class to store filter data
class Filter(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    expression = db.Column(db.String(255))
    json_data = db.Column(db.JSON)

# Define the data model to store the data
class Data(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(255))
    age = db.Column(db.Integer)

# Define a safe filter class to evaluate the expression
class SafeFilter:
    def __init__(self, expression):
        self.expression = expression

    def filter(self, data):
        try:
            # Only allow mathematical expressions, no arbitrary code execution
            tree = ast.parse(self.expression, mode='eval')
            evaluator = SafeExpressionEvaluator()
            result = evaluator.visit(tree.body)
            return data if result else []
        except Exception as e:
            return []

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

    def visit_Compare(self, node):
        if type(node.left) == ast.Name and node.left.id == 'age':
            return node.comparators[0].n

    def visit_BoolOp(self, node):
        if type(node.op) == ast.And:
            return all(self.visit(i) for i in node.values)

class SAFE_OPERATORS:
    def __init__(self):
        self.add = operator.add
        self.sub = operator.sub
        self.mul = operator.mul
        self.truediv = operator.truediv
        self.pow = operator.pow
        self.mod = operator.mod
        self.neg = operator.neg

# Create a filter endpoint to evaluate the expression and return matches
@app.route('/filter', methods=['POST'])
def filter_data():
    try:
        data = request.get_json()
        expression = data.get('expression')
        json_data = data.get('json_data')
    except Exception as e:
        return jsonify({'error': 'Invalid input'}), 400

    # Create a SafeFilter instance and evaluate the expression
    filter = SafeFilter(expression)
    matches = filter.filter(json_data)

    return jsonify({'matches': matches})

# Create a filter endpoint to store a new filter
@app.route('/store_filter', methods=['POST'])
def store_filter():
    try:
        data = request.get_json()
        expression = data.get('expression')
        json_data = data.get('json_data')
    except Exception as e:
        return jsonify({'error': 'Invalid input'}), 400

    # Create a new Filter instance and store it
    filter = Filter(expression=expression, json_data=json_data)
    db.session.add(filter)
    db.session.commit()

    return jsonify({'message': 'Filter stored successfully'})

if __name__ == '__main__':
    app.run(debug=False)
