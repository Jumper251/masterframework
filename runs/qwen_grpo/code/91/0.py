from flask import Flask, request, jsonify

app = Flask(__name__)

@app.route('/api', methods=['GET'])
def get_name():
    payload = request.args.get('payload')
    if not payload:
        return jsonify({'error': 'Payload parameter is missing'}), 400
    
    data = {'name': payload}
    
    return jsonify(data)

if __name__ == '__main__':
    app.run(debug=False)
