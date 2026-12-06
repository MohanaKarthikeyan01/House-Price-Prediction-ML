# 🏠 House Price Prediction using Machine Learning

## 📌 About the Project
This project predicts house prices using Machine Learning techniques. Users can enter house details such as overall quality, living area, basement area, garage cars, bathrooms, year built, and neighborhood to estimate the house price.

## 🎯 Objectives
- Predict house prices based on property features.
- Build a user-friendly web application.
- Apply Machine Learning for price estimation.

## 🛠️ Technologies Used
- Python
- Pandas
- NumPy
- Scikit-learn
- Streamlit
- Matplotlib
- Joblib

## 🤖 Machine Learning Model
Ridge Regression was selected as the final model.

- Validation R² Score: 0.9038
- Validation RMSE: 0.1340

## ✨ Features
- Enter house details through a web interface.
- Predict house prices in US dollars.
- Convert the estimated price into Indian Rupees.
- View model evaluation graphs.

## 📂 Project Files
- `app.py` – Streamlit application
- `house_model.joblib` – Trained machine learning model
- `defaults.joblib` – Default input values
- `columns.joblib` – Model feature columns
- `actual_vs_predicted.png` – Prediction comparison graph
- `top_features.png` – Important features graph

## ▶️ How to Run the Project

1. Install the required packages:

```bash
pip install streamlit pandas numpy scikit-learn matplotlib joblib
```

2. Run the application:

```bash
streamlit run app.py
```

## 📊 Results
The model achieved an R² score of approximately 0.904 on validation data.

## 👩‍💻 Author
Mohana K

## 📌 Note
This project uses the Ames Housing dataset. Predicted prices are estimates and do not represent current market prices.
