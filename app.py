from flask import Flask,render_template, request

app = Flask(__name__)

@app.route("/welcome")
def home():
    return "Hello from Flask"
@app.route("/bcode")
def home():
    return redirect(ur_for('Bcode.py')

@app.route("/api/items", methods=["GET", "POST"])
def items():
    if request.method == "POST":
        payload = request.get_json(silent=True) or {}
        return jsonify({"created": payload}), 201
    return jsonify({"items": []})

if __name__ == "__main__":
    app.run(debug=True)
