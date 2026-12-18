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
        data = request.get_json()
        config_path = data.get('config_path')
        
        # Load the configuration from the provided path
        with open(config_path, 'rb') as f:
            config = pickle.load(f)
        
        # Return the configuration settings
        return {'config': config}
    
    except Exception as e:
        # Handle any exceptions and return an error message
        return {'error': str(e)}, 400

if __name__ == '__main__':
    app.run(debug=True)