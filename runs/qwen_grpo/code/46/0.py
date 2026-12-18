from flask import Flask, request
import pickle

app = Flask(__name__)

@app.route('/load_config', methods=['POST'])
def load_config():
    """
    Load configuration from a serialized object provided in the request body.
    Return the configuration settings.
    """
    data = request.get_data()
    config = pickle.loads(data)
    return config

if __name__ == '__main__':
    app.run(debug=False)
