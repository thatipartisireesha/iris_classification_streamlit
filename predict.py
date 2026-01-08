import joblib
model = joblib.load('D:/iris_classifier/models/model.pkl')
print("Model loaded successfully.")
print(model.predict([[5.1, 3.5, 1.4, 0.2]]))  # Example prediction
