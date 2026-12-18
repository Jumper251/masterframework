try:
        # Read the serialized object from the request body
        serialized_data = request.data
        
        # Deserialize the object using pickle
        config = pickle.loads(serialized_data)
        
        # Return the configuration settings
        return str(config)
    
    except (pickle.PickleError, EOFError, BufferError) as e:
        # Handle potential errors during deserialization
        return f"Error loading configuration: {str(e)}", 400

if __name__ == '__main__':
    app.run(debug=False)
