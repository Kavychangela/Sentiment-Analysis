from flask import Flask, request, jsonify, render_template
from vaderSentiment.vaderSentiment import SentimentIntensityAnalyzer

app = Flask(__name__)
analyzer = SentimentIntensityAnalyzer()

def get_sentiment(text):
    score = analyzer.polarity_scores(text)

    if score['compound'] > 0.05:
        return "Bullish"
    elif score['compound'] < -0.05:
        return "Bearish"
    else:
        return "Neutral"

@app.route('/')
def home():
    return render_template("index.html")
    
@app.route('/analyze', methods=['POST'])
def analyze():
    data = request.json
    text = data.get("text", "")

    sentiment = get_sentiment(text)

    return jsonify({
        "text": text,
        "sentiment": sentiment
    })

import os

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)