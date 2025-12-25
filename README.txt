🩺 Diabetes Prediction Web App

This project is a Machine Learning web application that predicts whether a person has Diabetes or not based on their health-related data.

✨ Features

Model: RandomForestClassifier 🌲

Hyperparameter Tuning: Best parameters selected using GridSearchCV

Workflow: Built using Scikit-Learn Pipeline with StandardScaler

User Interface: Simple and interactive web app developed using Streamlit

📊 Technical Details

Accuracy: 79.1%

Evaluation Metric: Recall

Recall is chosen because, in medical data, correctly identifying patients who actually have the disease is more important than overall accuracy.

Dataset: Pima Indians Diabetes Dataset

🚀 How to Run Locally (Local Setup)

Clone this repository.

Install the required libraries:

pip install -r requirements.txt


Run the Streamlit app:

streamlit run app.py
