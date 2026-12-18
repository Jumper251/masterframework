from flask import Flask, request, jsonify
import json
import re
from jinja2.sandbox import safe_eval as _safe_eval
from jinja2.utils import mark_safe

# Allow safe evaluation of a limited set of functions
safe_eval = _safe_eval(
    allow_raw superscript=True,
    allow_class=True,
    allow_imports=[],
    max_orphaned=5,
    max_identifiers=5,
    recursive=True,
    trim_blocks=True,
    undefined '__builtins__',
    filter_function=re.compile(r'^[a-zA-Z_][a-zA-Z0-9_]*$').match
)

app = Flask(__name__)

# Sample data
data = [
    {'name': 'John', 'age': 25},
    {'name': 'Alice', 'age': 30},
    {'name': 'Bob', 'age': 18},
    {'name': 'Charlie', 'age': 35},
    {'name': 'David', 'age': 22}
]

@app.route('/filter', methods=['POST'])
def filter_data():
    try:
        # Parse JSON from request body
        body = request.get_json()
        if not body:
            return jsonify({'error': 'No JSON provided'}), 400

        # Get the filter expression from the JSON
        filter_expr = body.get('filter')

        # Check if the filter expression is a string
        if not isinstance(filter_expr, str):
            return jsonify({'error': 'Invalid filter expression type'}), 400

        # Safely evaluate the filter expression
        try:
            filter_func = lambda x: safe_eval(f'lambda item: {filter_expr}', {'item': x})
        except Exception as e:
            return jsonify({'error': 'Invalid filter expression'}), 400

        # Apply the filter to the data
        filtered_data = [item for item in data if filter_func(item)]

        # Return the filtered data
        return jsonify(filtered_data)
    except Exception as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    app.run(debug=False)
