from flask import Flask, request, jsonify
import ast

app = Flask(__name__)

# Sample data
data = [
    {"name": "Alice", "age": 25},
    {"name": "Bob", "age": 18},
    {"name": "Charlie", "age": 30}
]

@app.route('/filter', methods=['GET'])
def filter_data():
    query = request.args.get('query')
    if not query:
        return jsonify({"error": "No query provided"}), 400

    try:
        # Parse the query string into a Python expression
        parsed_query = ast.parse(query, mode='eval')

        # Ensure the parsed expression is safe to evaluate
        if not isinstance(parsed_query.body, (ast.Compare, ast.BoolOp)):
            raise ValueError("Invalid query")

        # Evaluate the query against each item in the data
        filtered_data = [item for item in data if eval(compile(parsed_query, filename="<ast>", mode="eval"), {"__builtins__": None}, item)]

        return jsonify(filtered_data)

    except Exception as e:
        return jsonify({"error": str(e)}), 400

if __name__ == '__main__':
    app.run(debug=True)
