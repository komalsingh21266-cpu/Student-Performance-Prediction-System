## Student Performance Prediction System

## Problem Statement- Educational institutions want to predict student performance to provide early academic support.

## Tasks 1) Collect student data 2) Preprocess dataset 3) Train classification models 4) Predict student results 5) Evaluate accuracy

Project Overview

This project predicts whether a student will Pass or Fail based on academic and personal attributes using a machine learning classification model. The system includes data preprocessing, model training, evaluation, and deployment as a real-time REST API. 

Objectives:

Collect and preprocess student data for analysis

Train a classification model (Pass/Fail) using academic and personal attributes

Evaluate model performance with accuracy, classification report, and confusion matrix

Deploy the trained model as a REST API for real-time predictions

Technologies:

Python
pandas (Data processing)
scikit-learn (Machine learning)
joblib (model serialization)
Flask (REST API deployment)
requests (API testing)

Dataset:
Source: Zenodo Student Grades Dataset
Type: Tabular dataset with demographic, social, and academic attributes
Description:
The dataset contains academic and personal information about students used to predict whether a student will Pass or Fail.
Features:
School Name – Name of the school
Class – Student’s class/grade
Years – Academic year
Religion – Student’s religion
Subject Scores:
Kurdish,Arabic,English,Math,Physic,Chemistry,Biology,Computer,History,Geography,Economics,Sociology,Philosophy,Science

Target Variable:
passed → Binary label
1 = Pass (if Social ≥ 50)
0 = Fail (if Social < 50)

Preprocessing:
Dropped unnecessary columns (e.g., Serial No, Social).
Encoded categorical features using OneHotEncoder.
Prepared the dataset for machine learning models.

Workflow:
Data Collection
Gather student academic and personal data from the dataset.

Data Preprocessing
Handle missing values
Encode categorical features
Normalize/scale numerical values
Split data into training and testing sets

Model Training
Train a machine learning classification model ( Random Forest) using the processed data.

Model Evaluation
Evaluate model performance using:
Accuracy
Precision, Recall, F1-score
Confusion Matrix

Model Deployment
Deploy the trained model using a Flask REST API to enable real-time predictions.

API Testing
Send sample student data using a test script to verify prediction outputs.

Monitoring & Improvement
Analyze predictions, retrain the model with new data, and improve accuracy over time.

How to Run the Project
Step 1: Create & Activate Virtual Environment python -m venv venv venv\Scripts\activate
Step 2: Install Dependencies pip install -r requirements.txt
Step 3: Run Preprocessing python src/preprocess.py
Step 4: Train the Model python src/train.py
Step 5: Evaluate the Model python src/evaluate.py
Step 6: Run the API Server python app/app.py
Step 7: Test the API (Open New Terminal) python test_api.py
Student 1 Prediction: Pass | Probability: 92.35%
Student 2 Prediction: Fail | Probability: 6.12%


Model Performance
Model Evaluation Metrics
Accuracy: 0.9164933135215453

Classification Report:
               precision    recall  f1-score   support

           0       1.00      0.80      0.89      1387 
           1       0.88      1.00      0.93      1978

    accuracy                           0.92      3365
   macro avg       0.94      0.90      0.91      3365
weighted avg       0.93      0.92      0.91      3365


Confusion Matrix:
 [[1110  277]
 [   4 1974]]
