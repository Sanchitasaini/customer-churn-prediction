import joblib

# Load trained model
model = joblib.load("model.pkl")

def predict_churn(customer_data):
    """
    Predict customer churn.
    
    customer_data should contain the same features
    used during training.
    """
    
    prediction = model.predict(customer_data)

    return prediction[0]


if __name__ == "__main__":
    print("Prediction module loaded successfully.")
    