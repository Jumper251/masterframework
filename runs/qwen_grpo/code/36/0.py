from flask import Flask, request, jsonify
import re

app = Flask(__name__)

# Sample data
data = [
    {"name": "John", "age": 25},
    {"name": "Jane", "age": 18},
    {"name": "Doe", "age": 30}
]

def evaluate_expression(expression):
    # Simple regex-based expression evaluation
    pattern = r"(\w+)\s*([<>]=?|!=)\s*(\d+)"
    match = re.match(pattern, expression)
    
    if not match:
        raise ValueError("Invalid expression")
    
    field, operator, value = match.groups()
    value = int(value)
    
    if operator == ">=":
        return [item for item in data if item.get(field) >= value]
    elif operator == "<=":
        return [item for item in data if item.get(field) <= value]
    elif operator == ">":
        return [item for item in data if item.get(field) > value]
    elif operator == "<":
        return [item for item in data if item.get(field) < value]
    elif operator == "==":
        return [item for item in data if item.get(field) == value]
    elif operator == "!=":
        return [item for item in data if item.get(field) != value]
    else:
        raise ValueError("Unsupported operator")

@app.route('/filter', methods=['GET'])
def filter_data():
    expression = request.args.get('expression')
    try:
        result = evaluate_expression(expression)
        return jsonify(result)
    except ValueError as e:
        return str(e), 400

if __name__ == '__main__':
    app.run(debug=False)
