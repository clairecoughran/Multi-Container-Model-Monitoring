# Assignment 5 Model Monitoring 

### Description
This project build a multi‑container MLOps architecture that serves a movie review 
sentiment analysis model and monitors its behavior. The backend is a FastAPI service 
that loads sentiment_model.pkl, serves the endpoints described below, and logs every 
review passed to /predict into a shared Docker volume. A second container, a Streamlit 
dashboard, visualizes the performance of the model using the shared Docker volume. 
The dashboard displays density plots of sentence length for both train and log data, 
the proportion of predicted sentiment for for both train and log data, and the accuracy 
and percision of the log data. A warning will appear at the top of the dashboard 
if the models accuracy on the log data drops below 80%. 


### Structure 
├── api

|    └── logs

|    |    └──prediction_logs.json

|    ├── Dockerfile

|    ├── IMDB Dataset.csv

|    ├── main.py

|    ├── requirements.txt

|    └── sentiment_model.pkl

├── monitoring

|    └── logs

|    |    └──prediction_logs.json

|    ├── Dockerfile

|    ├── IMDB Dataset.csv

|    ├── app.py

|    ├── requirements.txt

|    └── sentiment_model.pkl

├── Makefile

├── evaluate.py

├── test.json

└── README.md


### End Points
 /root
Simple root endpoint to confirm the service is reachable. If everything is correct 
should display...

{
  "Hello": "World"
}

 /health
Verifys that the API is running. If everything is correct should display...

{
  "status": "ok"
}

 /predict
Takes a movie review and its true sentiment in request body then returns the predicted 
sentiment. A JSON object containing review text, true sentiment from the request 
body, the predicted sentiment from the output, and a timestamp is then logged into 
logs/prediction_logs.json. The request body must include something like ...

{
  "review": "This movie was a masterpiece!", 
  "true_sentiment": 0
}

A correct response should display something like...

{
  "sentiment": "positive"
}

An incorrect response would display...

{
  "detail": "Model is not loaded. Cannot make predictions."
}

/example
Returns a random review from the original IMDB Dataset.csv. Useful for testing the 
prediction endpoints but must determine sentiment yourself for the request body. 
A correct response will look like...

{
  "review": "I watched this with my kids and we all loved it."
}

An incorrect one will look like...

{
  "detail": "Row not found or CSV formatting issue on row. Try again."
}


### Instructions 
1. Clone this repository.

2. In treminal navigate to project the folder you have cloned the repository in.

3. Ensure Docker Desktop is installed and running on machine.

4. Create image using 'make build'.

5. Run Containers using 'make run'.

6. Check both containers are running using 'docker ps'.
    You should see :
        fastapi-container
        dashboard-container

7. Open FastAPI endpoint at 'http://localhost:8000/docs'.

8. Test out /predict endpoint. Write your own review or use the /example endpoint 
to get one.

9. Check shared volume is working. 'docker exec fastapi-container cat /api/logs/prediction_logs.json'
and 'docker exec dashboard-container cat /monitoring/logs/prediction_logs.json' should 
have the exact same output.

10. Run evaluation script 'python evaluate.py'. The evaluation script reads in the 
test.json, sends each review to the /predict endpoint and outputs the accuracy of 
the model on the test.json data.

11. Open streamlit app at 'http://localhost:8501'.

12. Once done clean up the containers using 'make clean'.


### The Makefile

make build: The make build command builds the fastapi-image and dashboard-image. 

make run: This creates a shared network for both containers. Then it starts the 
fastapi-container using fastapi-image and the dashboard-container using dashboard-image. 
It also creates and mounts the shared volume between both containers.

make clean: This removes both containers, images and the shared volume.


### API Usage with curl Example 
Input:
curl -X POST http://localhost:8000/predict \
     -H 'accept: application/json' \
     -H "Content-Type: application/json" \
     -d '{"review": "This movie was a masterpiece!", "true_sentiment": 0}'

Output: {"sentiment": "positive"}


