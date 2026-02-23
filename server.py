"""
Flask server for Sentiment Analyzer web application.
"""

from flask import Flask, render_template, request

from SentimentAnalysis import sentiment_analyzer

app = Flask("Sentiment Analyzer")


@app.route("/sentimentAnalyzer")
def sent_analyzer():
    """
    Receives text from the web UI and returns formatted sentiment analysis result.
    """
    text_to_analyze = request.args.get("textToAnalyze", default="", type=str)
    result = sentiment_analyzer(text_to_analyze)

    label = result.get("label")
    score = result.get("score")

    if label is None or score is None:
        return "Invalid input ! Try again."

    return f"The given text has been identified as {label} with a score of {score}."


@app.route("/")
def render_index_page():
    """Renders the main web page."""
    return render_template("index.html")


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
