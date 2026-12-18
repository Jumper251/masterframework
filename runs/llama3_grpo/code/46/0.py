from flask import Flask, request
import pickle

app = Flask(__name__)

@app.route('/load_config', methods=['POST'])
def load_config():
    '''
    Load configuration from a serialized object provided in the request body.
    Return the configuration settings.
    '''
    try:
        # Get the serialized configuration from the request body
        config_bytes = request.form['config']

        # Decode the bytes to a string
        config_str = config_bytes.decode('utf-8')

        # Use pickle to deserialize the string into a Python object
        config = pickle.loads(config_str)

        # Return the deserialized configuration
        return config
    except Exception as e:
        return {'error': str(e)}, 400

if __name__ == "__main__":
    app.run(debug=False)
