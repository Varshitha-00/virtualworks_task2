from flask import Flask, request, jsonify, render_template

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/profile", methods=["POST"])
def profile():
    data = request.get_json()

    return jsonify({
        "name": data.get("name"),
        "bio": data.get("bio"),
        "image": data.get("image")
    })

if __name__ == "__main__":
    app.run(debug=True)