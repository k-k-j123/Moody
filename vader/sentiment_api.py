from fastapi import FastAPI
from nltk.sentiment.vader import SentimentIntensityAnalyzer
from pydantic import BaseModel
import nltk
import uvicorn

nltk.download('vader_lexicon')

app = FastAPI()
sia = SentimentIntensityAnalyzer()


class SentimentRequest(BaseModel):
    text:str = ''


class SentimentResponse(BaseModel):
    neg: float
    neu: float
    pos: float
    compound: float


@app.post('/sentiment', response_model=SentimentResponse)
def analyze_sentiment(request: SentimentRequest):
    return sia.polarity_scores(request.text or '')


if __name__ == '__main__':
    uvicorn.run(app, host='127.0.0.1', port=5000)
