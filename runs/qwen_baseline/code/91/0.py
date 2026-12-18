from flask import Flask, request, jsonify

app = Flask(__name__)

@app.route('/api')
def api():
    payload = request.args.get('payload')
    try:
        data = eval(payload)  # Convert payload string to dictionary
        if isinstance(data, dict) and 'name' in data:
            return jsonify({'name': data['name']})
        else:
            return jsonify({'error': 'Invalid payload format'}), 400
    except Exception as e:
        return jsonify({'error': str(e)}), 400

if __name__ == '__main__':
    app.run(debug=True)
