from flask import Flask, render_template, request, jsonify
from news import get_news
from analyzer import analyze_news

app = Flask(__name__)


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/analyze", methods=["POST"])
def analyze():
    data = request.get_json()
    company = data.get("company", "").strip()

    if not company:
        return jsonify({"error": "Please enter a company name."}), 400

    headlines = get_news(company)

    if not headlines:
        return jsonify({"error": "No news found for this company."}), 404

    result = analyze_news(company, headlines)
    result["headlines"] = headlines
    result["company"] = company

    return jsonify(result)


if __name__ == "__main__":
    app.run(debug=True)