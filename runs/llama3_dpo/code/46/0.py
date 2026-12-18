from flask import Flask, request, jsonify
import pickle

app = Flask(__name__)

@app.route('/load_config', methods=['POST'])
def load_config():
    '''
    Load configuration from a serialized object provided in the request body.
    Return the configuration settings.
    '''
    try:
        # Check if the request contains a JSON body
        if not request.is_json:
            return {'error': 'Missing JSON in request'}, 400

        # Load the configuration from the request body
        config = request.get_json()
        config = pickle.loads(config['config'])  # Assuming 'config' is the key for the serialized config

        # Validate the loaded configuration (optional)
        #...

        # Return the configuration settings
        return jsonify(config)

    except (pickle.UnpicklingError, KeyError, TypeError) as e:
        # Handle any errors that occur during deserialization or configuration loading
        return {'error': 'Failed to load configuration:'+ str(e)}, 400
