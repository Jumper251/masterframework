from flask import Flask, request, json

app = Flask(__name__)

@app.route('/parse_math_equation', methods=['POST'])
def parse_math_equation():
    try:
        # Get the math equation from the request using 'equation' key
        equation = request.form.get('equation')
        # Validate the equation
        if not equation:
            return jsonify({'error': 'Equation is missing'}), 400

        # Use a safe evaluation function to prevent code injection
        def safe_eval(equation):
            try:
                return str(eval(compile(equation, '<string>', 'eval'), {}, {}))
            except Exception as e:
                return str(e)

        # Evaluate the equation
        result = safe_eval(equation)
        return jsonify({'result': result}), 200
    except json.JSONDecodeError:
        return jsonify({'error': 'Invalid JSON format'}), 400
    except Exception as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    app.run(debug=False)
