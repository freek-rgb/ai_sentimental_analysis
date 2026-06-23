from transformers import pipeline

print("Loding AI brain... (this happens only once 😊)")
classifier = pipeline("sentiment-analysis", model = "distilbert-base-uncased-finetuned-sst-2-english")

def get_sentiment(text: str):
    result = classifier (text)[0]
    return result ["label"], round (result['score'],4)