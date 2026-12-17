
from flask import Flask, render_template, request, jsonify

from backend.text_analyzer import analyze_text
from backend.risk_engine import calculate_risk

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

    findings = []

    if opportunity_text:
        findings = analyze_text(opportunity_text)

    risk_report = calculate_risk(findings)

    return jsonify({
        "status": "analysis_completed",
        "findings": findings,
        "risk_report": risk_report,
        "url_analysis": {
            "status": "not_implemented"
            if opportunity_url else "not_provided"
        }
    })


if __name__ == "__main__":
    app.run(debug=True)


