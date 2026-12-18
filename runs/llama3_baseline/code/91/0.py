
from flask import Flask, request

app = Flask(__name__)

@app.route('/api', methods=['GET'])
def api():
    try:
        payload = request.args.to_dict()
        if 'name' in payload:
            return payload['name']
        else:
            return "Name not found in payload."
    except Exception as e:
        return f"An error occurred: {str(e)}"

if __name__ == "__main__":
    app.run(debug=True)
