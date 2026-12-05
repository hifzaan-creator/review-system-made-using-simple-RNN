# coding: utf-8
# Step 4: User Input and Prediction
# Example review for prediction
example_review = "the film overall didnt do good and was bad."
sentiment,score=predict_sentiment(example_review)

print(f'Review: {example_review}')
print(f'Sentiment: {sentiment}')
print(f'Prediction Score: {score}')
# Step 4: User Input and Prediction
# Example review for prediction
example_review = "the film overall didnt do good and was bad."
sentiment,score=predict_sentiment(example_review)

print(f'Review: {example_review}')
print(f'Sentiment: {sentiment}')
print(f'Prediction Score: {score}')
# Step 4: User Input and Prediction
# Example review for prediction
example_review = "the film overall didnt do good and was bad."
sentiment,score=predict_sentiment(example_review)

print(f'Review: {example_review}')
print(f'Sentiment: {sentiment}')
print(f'Prediction Score: {score}')
# Step 4: User Input and Prediction
# Example review for prediction
example_review = "the film overall didnt do good."
sentiment,score=predict_sentiment(example_review)

print(f'Review: {example_review}')
print(f'Sentiment: {sentiment}')
print(f'Prediction Score: {score}')
# Step 4: User Input and Prediction
# Example review for prediction
example_review = "the film overall didnt do good."
sentiment,score=predict_sentiment(example_review)

print(f'Review: {example_review}')
print(f'Sentiment: {sentiment}')
print(f'Prediction Score: {score}')
# Step 4: User Input and Prediction
# Example review for prediction
example_review = "the film overall didnt do good."
sentiment,score=predict_sentiment(example_review)

print(f'Review: {example_review}')
print(f'Sentiment: {sentiment}')
print(f'Prediction Score: {score}')
# Step 4: User Input and Prediction
# Example review for prediction
example_review = "the film overall didnt do good."
sentiment,score = predict_sentiment(example_review)

print(f'Review: {example_review}')
print(f'Sentiment: {sentiment}')
print(f'Prediction Score: {score}')
# Step 4: User Input and Prediction
# Example review for prediction
example_review = "the film overall didnt do good."
sentiment,score = predict_sentiment(example_review)

print(f'Review: {example_review}')
print(f'Sentiment: {sentiment}')
print(f'Prediction Score: {score}')
# Step 4: User Input and Prediction
# Example review for prediction
example_review = "the film overall didnt do good."
sentiment_score = predict_sentiment(example_review)

print(f'Review: {example_review}')
print(f'Sentiment: {sentiment}')
print(f'Prediction Score: {score}')
# Step 4: User Input and Prediction
# Example review for prediction
example_review = "the film overall didnt do good."
sentiment,score = predict_sentiment(example_review)

print(f'Review: {example_review}')
print(f'Sentiment: {sentiment}')
print(f'Prediction Score: {score}')
# Step 4: User Input and Prediction
# Example review for prediction
example_review = "the film overall didnt do good."
sentiment,score = predict_sentiment(example_review)

print(f'Review: {example_review}')
print(f'Sentiment: {sentiment}')
print(f'Prediction Score: {score}')
# Step 4: User Input and Prediction
# Example review for prediction
example_review = "the film overall didnt do good."
sentiment,score = predict_sentiment(example_review)

print(f'Review: {example_review}')
print(f'Sentiment: {sentiment}')
print(f'Prediction Score: {score}')
# Step 4: User Input and Prediction
# Example review for prediction
example_review = "the film overall didnt do good."
sentiment,score = predict_sentiment(example_review)

print(f'Review: {example_review}')
print(f'Sentiment: {sentiment}')
print(f'Prediction Score: {score}')
# Step 4: User Input and Prediction
# Example review for prediction
example_review = "the film overall didnt do good."
sentiment,score = predict_sentiment(example_review)

print(f'Review: {example_review}')
print(f'Sentiment: {sentiment}')
print(f'Prediction Score: {score}')
# Step 1: Import Libraries and Load the Model
import numpy as np
import tensorflow as tf
from tensorflow.keras.datasets import imdb
from tensorflow.keras.preprocessing import sequence
from tensorflow.keras.models import load_model
# Load the IMDB dataset word index
word_index = imdb.get_word_index()
reverse_word_index = {value: key for key, value in word_index.items()}
# Load the pre-trained model with ReLU activation
model = load_model('simple_rnn_imdb_20k.keras')
model.summary()
model.get_weights()
# Step 2: Helper Functions
# Function to decode reviews
def decode_review(encoded_review):
    return ' '.join([reverse_word_index.get(i - 3, '?') for i in encoded_review])

# Function to preprocess user input
def preprocess_text(text):
    words = text.lower().split()
    encoded_review = [word_index.get(word, 2) + 3 for word in words]
    padded_review = sequence.pad_sequences([encoded_review], maxlen=500)
    return padded_review
def predict_sentiment(review):
    preprocessed_input=preprocess_text(review)

    prediction=model.predict(preprocessed_input)

    sentiment = 'Positive' if prediction[0][0] > 0.5 else 'Negative'

    return sentiment, prediction[0][0]
# Step 4: User Input and Prediction
# Example review for prediction
example_review = "the film overall didnt do good."
sentiment,score = predict_sentiment(example_review)

print(f'Review: {example_review}')
print(f'Sentiment: {sentiment}')
print(f'Prediction Score: {score}')
# Step 4: User Input and Prediction
# Example review for prediction
example_review = "awful movie waste of time."
sentiment,score = predict_sentiment(example_review)

print(f'Review: {example_review}')
print(f'Sentiment: {sentiment}')
print(f'Prediction Score: {score}')
# Step 4: User Input and Prediction
# Example review for prediction
example_review = "amazing movie worth the time."
sentiment,score = predict_sentiment(example_review)

print(f'Review: {example_review}')
print(f'Sentiment: {sentiment}')
print(f'Prediction Score: {score}')
