"""
AI Sentiment Analyzer - Detect sentiment in text.
"""
import json
from textblob import TextBlob
from typing import Dict, List

class SentimentAnalyzer:
    def __init__(self):
        self.results: List[Dict] = []

    def analyze(self, text: str) -> Dict:
        blob = TextBlob(text)
        p = blob.sentiment.polarity
        label = "positive" if p > 0.1 else ("negative" if p < -0.1 else "neutral")
        return {"text": text[:100], "polarity": round(p, 3), "label": label}

    def analyze_batch(self, texts: List[str]):
        self.results = [self.analyze(t) for t in texts]
        return self.results

    def report(self, output: str = "sentiment.json"):
        pos = sum(1 for r in self.results if r["label"] == "positive")
        neg = sum(1 for r in self.results if r["label"] == "negative")
        neu = sum(1 for r in self.results if r["label"] == "neutral")
        summary = {"total": len(self.results), "positive": pos, "negative": neg, "neutral": neu}
        with open(output, "w") as f:
            json.dump({"summary": summary, "results": self.results}, f, indent=2)
        print(f"Positive: {pos}, Negative: {neg}, Neutral: {neu}")

if __name__ == "__main__":
    a = SentimentAnalyzer()
    a.analyze_batch(["I love this!", "This is terrible.", "It's okay."])
    a.report()
