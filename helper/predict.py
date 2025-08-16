import pickle
import numpy as np

def load_model():
    with open('saved_steps.pkl', 'rb') as file:
        data = pickle.load(file)
    return data

data = load_model()
regressor = data["model"]
le_country = data["le_country"]
le_education = data["le_education"]

def predict_salary(country, education, experience):
    try:
        X = np.array([[country, education, experience]])
        X[:, 0] = le_country.transform(X[:, 0])
        X[:, 1] = le_education.transform(X[:, 1])
        X = X.astype(float)

        y_pred = regressor.predict(X)
        return round(y_pred[0], 2)
    except Exception as e:
        return f"Error: {str(e)}"

def get_countries():
    return [
        "United States", "India", "United Kingdom", "Germany", "Canada",
        "Brazil", "France", "Spain", "Australia", "Netherlands",
        "Poland", "Italy", "Russian Federation", "Sweden",
    ]

def get_education_levels():
    return [
        "Less than a Bachelors", "Bachelor’s degree",
        "Master’s degree", "Post grad"
    ]
