# Customer Churn Prediction

## Overview

Customer Churn Prediction is a Machine Learning project that predicts whether a telecom customer is likely to leave the company based on customer demographics, account information, and service usage.

## Dataset

IBM Telco Customer Churn Dataset

* Original records: 7043
* Cleaned records: 7032

## Features

* Gender
* Senior Citizen
* Partner
* Dependents
* Tenure
* Phone Service
* Internet Service
* Contract Type
* Monthly Charges
* Total Charges

## Technologies Used

* Python
* Pandas
* NumPy
* Scikit-Learn
* Streamlit
* Joblib

## Machine Learning Model

Random Forest Classifier

## Model Performance

Accuracy: 78.5%

## Project Structure

Customer-Churn-Prediction

├── data

│   ├── churn.csv

│   └── cleaned.csv

├── src

│   ├── preprocess.py

│   ├── train.py

│   └── predict.py

├── app.py

├── model.pkl

├── requirements.txt

├── README.md

└── .gitignore

## Installation

1. Clone the repository

2. Install dependencies

pip install -r requirements.txt

3. Run preprocessing

python src/preprocess.py

4. Train the model

python src/train.py

5. Run the application

streamlit run app.py

## Results

* Successfully cleaned and preprocessed telecom customer data.
* Built a Random Forest model for churn prediction.
* Achieved approximately 78.5% accuracy.
* Developed a simple Streamlit web interface.

## Future Improvements

* Real-time churn prediction using all customer features.
* Hyperparameter tuning.
* Deployment on Streamlit Cloud.
* Improved UI and visualization dashboards.
