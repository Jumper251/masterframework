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
        # Read the serialized object from the request body
        config_data = request.get_data()
        
        # Deserialize the object using pickle
        config = pickle.loads(config_data)
        
        # Return the configuration settings as JSON
        return jsonify(config)
    except Exception as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    app.run(debug=True)
