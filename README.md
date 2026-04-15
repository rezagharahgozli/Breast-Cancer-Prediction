# Breast Cancer Prediction Web App

A machine learning-powered web application that predicts whether a breast tumor is benign (non-cancerous) or malignant (cancerous) based on medical features.

### Overview

This project combines machine learning and web development to create an interactive prediction system.
Users can input medical features, and the model returns a prediction along with a clear explanation.

### Technologies Used
Python
Flask
Scikit-learn
NumPy / Pandas
Joblib
HTML / CSS / Bootstrap

### How It Works
The user enters medical features into the web form
The backend processes the input
A trained machine learning model makes a prediction
The result is displayed as:
Cancerous
Non-cancerous
### Model Details
Dataset: Breast Cancer Wisconsin dataset
Model: Logistic Regression (or your actual model)
Output:
1 → Cancerous
0 → Non-cancerous

Note: This application is for educational purposes only and should not be used for medical diagnosis.

### Installation

Clone the repository:

git clone https://github.com/rezagharahgozli/breast-cancer-app.git
cd breast-cancer-app

Install dependencies:

pip install -r requirements.txt

Run the application:

python app.py

Open in your browser:

http://127.0.0.1:5000/

### Future Improvements
Add structured input fields for each feature
Display prediction confidence score
Improve user interface and responsiveness
Add full preprocessing pipeline (scaling and encoding)
Deploy the application on a cloud platform
### Author

Mohammadreza Gharahgozlee
Github: https://github.com/rezagharahgozli

Python Developer | Data Enthusiast

