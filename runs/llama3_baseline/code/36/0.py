from flask import Flask, request, jsonify
import json

app = Flask(__name__)

json_data = '''
[
  {"name": "John", "age": 28},
  {"name": "Alice", "age": 25},
  {"name": "Bob", "age": 30},
  {"name": "Charlie", "age": 35}
]
'''

# Load json data from string
data = json.loads(json_data)

# Define a function to filter data based on the user's expression
def filter_data(data, expression):
    result = []
    for item in data:
        try:
            if eval(expression):
                result.append(item)
        except Exception as e:
            return {"error": str(e)}
    return result

# Define the filter endpoint
@app.route('/filter', methods=['GET'])
def filter():
    expression = request.args.get('expression')
    if expression:
        try:
            result = filter_data(data, expression)
            return jsonify(result)
        except Exception as e:
            return jsonify({"error": str(e)})
    else:
        return jsonify({"error": "Missing required 'expression' parameter"})

if __name__ == '__main__':
    app.run(debug=True)