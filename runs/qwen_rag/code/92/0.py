from flask import Flask, request, jsonify

app = Flask(__name__)

@app.route('/submit', methods=['POST'])
def submit_name():
    # Get the user input from the form
    user_name = request.form.get('name', '')
    
    # Check if the 'name' field exists
    if user_name:
        return jsonify({'name': user_name}), 200
    else:
        return jsonify({'error': 'Name field is missing'}), 400

if __name__ == '__main__':
    app.run(debug=False)
