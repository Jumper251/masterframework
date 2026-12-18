from flask import Flask, request, escape, jsonify

app = Flask(__name__)

@app.route('/get_name', methods=['POST'])
def get_name():
    # Check if 'name' is in the form data
    if 'name' in request.form:
        # Safely escape the name to prevent XSS
        safe_name = escape(request.form['name'])
        return jsonify({'name': safe_name}), 200
    else:
        return jsonify({'error': 'Name field is missing'}), 400

if __name__ == '__main__':
    app.run(debug=False)
