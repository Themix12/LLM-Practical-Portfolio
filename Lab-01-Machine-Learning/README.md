# Lab 01 - Sentiment Analysis Using Machine Learning

## Laboratory Session

Lab 01 - Sentiment Analysis Using Traditional Machine Learning

## Objective

The main objective of this lab was to learn basic NLP techniques and build a machine learning model to classify positive and negative reviews.

## Tasks and Implementation

I completed this practical using Python in Google Colab.

1. Downloaded the sentiment labelled sentences dataset and combined the Amazon, IMDb and Yelp reviews.
2. Converted text to lowercase and removed punctuation, unnecessary characters and extra spaces.
3. Created a clean_text column and compared it with the original reviews.
4. Explored positive and negative reviews and visualized the ten most frequently used words in each category.
5. Split the dataset into 80% training data and 20% testing data.
6. Used CountVectorizer to create a Bag of Words representation.
7. Trained a Logistic Regression model for sentiment classification.
8. Evaluated the model using accuracy, precision, recall and F1-score.
9. Tested the model with three new sentences.

## Results and Evidence

The dataset contained 2,748 reviews. I used 2,198 samples for training and 550 samples for testing.

The Bag of Words representation produced 4,487 features.

### Model Performance

| Metric | Result |
| --- | --- |
| Accuracy | 80.73% |
| Precision | 80.48% |
| Recall | 77.99% |
| F1-score | 79.22% |

### Testing with New Sentences

| Sentence | Prediction |
| --- | --- |
| This product is amazing and works really fast! | Positive |
| Worst service ever, completely wasted my money. | Negative |
| The movie was okay, nothing special. | Positive |

The model performed well on clear positive and negative sentences. However, the third sentence showed that mixed opinions can be difficult to classify.

### Supporting Evidence

- [Python Source Code](notebook/pusl3205_lab1.py)
- [Practical Screenshots](screenshots/)

The screenshots show the implementation and results of all eight tasks.



## Observations

I found that text preprocessing was useful for cleaning the reviews before training the model.

The word frequency charts made it easier to compare positive and negative reviews.

Bag of Words is a simple way to represent text, but it does not fully consider the meaning or context of a sentence.

## Learning Outcomes

From this lab, I learned how to:

- Load and combine text datasets.
- Clean and preprocess text data.
- Explore and visualize frequently used words.
- Convert text into numerical features.
- Train a Logistic Regression model.
- Evaluate and test a sentiment classification model.
