from fastapi import FastAPI
from model import get_sentiment

app= FastAPI()

@app.get("/")
def home():
    return {"message":"This Api Is Live and listening! "}

@app.get("/predict")
def predict (text:str):
    label, score = get_sentiment(text)
    return {"label":label, "score":score}

@app.get('/info') 
def get_info():
    return{
        "model_name":"distilbert-base-uncased",
        "status":"online",
        "developer":"shiv"
    }   