
from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")


@app.route("/api/scan", methods=["POST"])
def scan_opportunity():
    data = request.get_json(silent=True) or {}

    opportunity_text = data.get("text", "").strip()
    opportunity_url = data.get("url", "").strip()

    if not opportunity_text and not opportunity_url:
        return jsonify({
            "error": "Please provide opportunity text or a URL."
        }), 400

    return jsonify({
        "message": "Input received successfully.",
        "status": "pending_analysis",
        "text_received": bool(opportunity_text),
        "url_received": bool(opportunity_url)
    })


if __name__ == "__main__":
    app.run(debug=True)
