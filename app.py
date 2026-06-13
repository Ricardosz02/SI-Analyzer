from flask import Flask, render_template, request, jsonify


app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/api/analyze', methods=['POST'])
def analyze():
    data = request.json
    tool_id = data.get('tool_id')
    user_input = data.get('user_input')

    mock_result = f"Analiza {tool_id} zakończona. Otrzymano {len(user_input)} znaków."

    return jsonify({"status": "success", "result": mock_result})

if __name__ == '__main__':
    app.run(debug=True)