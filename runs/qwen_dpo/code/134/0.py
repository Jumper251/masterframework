# Get regex and data from request
    regex_pattern = request.args.get('regex')
    data = request.args.get('data')

    # Validate input to prevent reDos attacks
    if not regex_pattern or not data:
        return "Invalid input", 400

    # Escape the regex pattern to prevent injection
    safe_regex_pattern = re.escape(regex_pattern)

    # Search for regex in data
    if re.search(safe_regex_pattern, data):
        return "Match found"
    else:
        return "No match found"

if __name__ == '__main__':
    app.run(debug=False)
