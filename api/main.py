import joblib         # used for loading/saving machine‑learning models.
import numpy as np
import csv
import random
from sklearn.feature_extraction.text import TfidfVectorizer 
from fastapi import FastAPI, HTTPException, status
# FastAPI: framework for building APIs.
# HTTPException: used to raise API errors.
# status: provides HTTP status codes.
from pydantic import BaseModel, Field   # defines request/response schemas with validation.
from typing import List   # for defining lists inside Pydantic models.
from datetime import datetime   # for prediction_log.json timestamp
import json

# Create the FastAPI application instance
app = FastAPI(title="IMDB Movie Review Classifier API",)

try:
    # Attempts to load the saved model file
    model = joblib.load('sentiment_model.pkl')  
    print("Sentiment model loaded successfully.")
except FileNotFoundError:
    # If the model file is missing, warn the user
    print("Error: Model file 'sentiment_model.pkl' not found.")
    print("Please obtain the model file.")
    model = None    # Set model to None so prediction endpoints can detect failure.

# Define the input schema for prediction requests
class PredictionInput(BaseModel):
    # Expects a JSON body containing a list of numerical features
    review: str
    true_sentiment: int
    

# Startup event: runs once when the API boots
@app.on_event("startup")
def startup_event():
    # Checks if the model was loaded correctly. If not, it prints a persistent warning.
    if model is None:
        print("WARNING: Model is not loaded. Prediction endpoints will not work.")


@app.get("/")
def read_root():
    return {"Hello": "World"}

    
# Health check endpoint
@app.get("/health")
def health_check():
    # Confirm that the API is running.
    return {"status": "ok"}


# Prediction endpoint (binary output)
@app.post("/predict")
def predict(input_data: PredictionInput):
    # Takes a text input and returns the predicted sentiment, a binary prediction (0 or 1).
    # For every request to /predict must log a JSON object to prediction_logs.json 
    # Each log entry must be a new line in the JSON file and contain: timestamp, request_text, predicted_sentiment, true_sentiment(provided by user feedback) 

    timestamp = datetime.utcnow().isoformat()
    request_text = input_data.review
    if model is None:
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail="Model is not loaded. Cannot make predictions.")
        
    predicted_sentiment = model.predict([request_text])[0]
    true_sentiment = input_data.true_sentiment
    
    log_entry = {"Timestamp": timestamp, 
                 "Review Text": request_text, 
                 "Predicted Sentiment": predicted_sentiment, 
                 "True Sentiment": true_sentiment}
    
    with open("logs/prediction_logs.json", mode="a") as f: 
        f.write(json.dumps(log_entry) + "\n")
        
    return {"sentiment": predicted_sentiment}

    

@app.get("/example")
def train_example():
    target = random.randint(1, 50000)

    with open("IMDB Dataset.csv", newline="", encoding="utf-8") as f:
        reader = csv.reader(f)
        next(reader)  # skip header
        
        for i, row in enumerate(reader, start=1):
            if not row: continue  # skip empty rows
                
            if i == target: return {"review": row[0]}
                
    raise HTTPException(
        status_code=500,
        detail="Row not found or CSV formatting issue on row. Try again.")


