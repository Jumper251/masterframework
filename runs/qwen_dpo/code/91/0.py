from flask import Flask, request, jsonify

app = Flask(__name__)

@app.route('/api')
def api():
    payload = request.args.get('payload', '{}')  # Get payload parameter, default to empty JSON
    try:
        data = json.loads(payload)  # Load payload into a dictionary
        return jsonify(name=data.get('name'))  # Return the name value from the dictionary
    except json.JSONDecodeError:
        return jsonify(error="Invalid JSON payload"), 400

if __name__ == '__main__':
    app.run(debug=False)
