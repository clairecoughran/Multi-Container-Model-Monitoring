import pandas as pd
from matplotlib import pyplot as plt
import joblib
import plotly.express as px
from sklearn.metrics import accuracy_score, precision_score
import streamlit as st
import json

# Read in data from prediction_logs.json
logs = []

with open("logs/prediction_logs.json", "r") as f:
    for line in f:
        logs.append(json.loads(line))

logs_df = pd.DataFrame(logs)

# Clean up predicted and true data
logs_df['text'] = logs_df['Review Text']
logs_df['pred'] = logs_df['Predicted Sentiment'].replace({"negative": 0, "positive": 1})
logs_df['true'] = logs_df['True Sentiment'].replace({"negative": 0, "positive": 1})

# Load train data and model
train_df = pd.read_csv('IMDB Dataset.csv')

def load_model():
    # loads the pre-trained model
    model = joblib.load('sentiment_model.pkl')
    return model

model = load_model()

# Make predictions
train_df['pred'] = model.predict(train_df['review'])

# Clean up predicted and true data for train data
train_df['pred'] = train_df['pred'].replace({"negative": 0, "positive": 1})
train_df['sentiment'] = train_df['sentiment'].replace({"negative": 0, "positive": 1})


# Data Drift Analysis: Create a histogram or density plot comparing the distribution of sentence 
# lengths from your IMDB Dataset.csv against the lengths from the logged inference requests.

# Compute text length
logs_df['text len'] = logs_df['text'].apply(len)
train_df['text len'] = train_df['review'].apply(len)


# Plot
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10, 5), sharex=False)

# First histogram
ax1.hist(logs_df['text len'], color='purple')
ax1.set_title('Log Data')
ax1.set_ylabel('Frequency')

# Second histogram
ax2.hist(train_df['text len'], color='pink')
ax2.set_title('Train Data')

fig.supxlabel('Number of Characters and Spaces')

# Target Drift Analysis: Create a bar chart showing the distribution of predicted sentiments from 
# the logs vs trained sentiments

# Create a bar chart showing the distribution of predicted sentiments from the logs vs trained sentiments
# 1 bar totalling 100% for each log and train data split by proportion of 1 and 0
train_1_prop = sum(train_df['pred']) / len(train_df['pred'])
train_0_prop = 1 - train_1_prop
log_1_prop = sum(logs_df['pred']) / len(logs_df['pred'])
log_0_prop = 1 - log_1_prop

# Create dataframe 
bar_df = pd.DataFrame({'Dataset': ['Train', 'Log', 'Train', 'Log'], 'Sentiment': ['Positive', 'Positive', 'Negative', 'Negative'], 
                       'Predicted Proportion': [train_1_prop, log_1_prop, train_0_prop, log_0_prop]})
# Plot
fig_bar = px.bar(bar_df, x='Dataset', y='Predicted Proportion', color='Sentiment', width=800, height=600, 
                 color_discrete_map={'Negative': 'rgb(160, 89, 160)', 'Positive': 'rgb(92, 83, 165)'})


# Model Accuracy & User Feedback: From the true_sentiment logged in the logs, calculate and 
# display the model's accuracy and precision based on all collected feedback.
y_true = logs_df['true'].astype(int)
y_pred = logs_df['pred'].astype(int)

accuracy = accuracy_score(y_true, y_pred)
precision = precision_score(y_true, y_pred, average='binary')


# Streamlit app 
if accuracy < 0.8: 
    st.error('Accuracy has fallen below 80')
    
## Title
st.title('Movie Review Sentiment Model Monitor')

## Short Description 
st.text('This dashboard monitors an app that takes a movie review and classifies it as positive or negative using TF-IDF Vectorization and Multinomial Naive Bayes Classification.')

## Data Drift Analysis
st.header('Data Drift Analysis')
st.subheader('Density Plot Comparing Sentence Lengths (Training vs Inference Logs)')
st.pyplot(fig)

## Target Drift Analysis
st.header('Target Drift Analysis')
st.subheader('Proportion of Predicted Sentiment for Training Data and Model Log')
st.plotly_chart(fig_bar)
             
## Model Accuracy & User Feedback w/ Implement Alerting
st.header('Model Performance')
st.subheader('Accuracy: ' +  str(accuracy))
st.subheader('Precision: ' +  str(precision))



