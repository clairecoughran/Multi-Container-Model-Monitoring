import requests
import json

#Create  Evaluation Script (evaluate.py) in the root directory of your project.
# Use the test.json file to read in data [{"text": "...", "true_label": "positive"}, ...]
with open('test.json', "r") as f:
    data = json.load(f)

# Loop through each item in test.json and send the text to the /predict endpoint  http://localhost:8000/predict
correct = 0

for item in data: 
    review = item['text']
    true = item['true_label']
    true = 1 if item["true_label"] == "positive" else 0
    # Send request to FastAPI
    response = requests.post("http://localhost:8000/predict", json={"review": review, "true_sentiment": true})
    pred = response.json()["sentiment"]
    pred_int = 1 if pred == "positive" else 0
    # Calculate correctness for accuracy
    if true == pred_int: correct += 1
        
# Print final accuracy score
print('Test Accuracy:' , str(correct/len(data)))