import streamlit as st
import pandas as pd
import numpy as np
import joblib

st.set_page_config(page_title="House Price Predictor", page_icon="🏠")

model = joblib.load('house_model.joblib')
defaults = joblib.load('defaults.joblib')
columns = joblib.load('columns.joblib')

neighborhoods = sorted(c.replace('Neighborhood_', '') for c in columns
                       if c.startswith('Neighborhood_'))

st.title("🏠 House Price Prediction")
st.write("Enter house details to predict the price.")

quality = st.slider("Overall Quality (1-10)", 1, 10, 6)
area = st.number_input("Living Area (sq ft)", 300, 6000, 1500)
basement = st.number_input("Basement Area (sq ft)", 0, 6000, 1000)
garage = st.selectbox("Garage Cars", [0, 1, 2, 3, 4], index=2)
bath = st.selectbox("Full Bathrooms", [0, 1, 2, 3], index=2)
year = st.slider("Year Built", 1872, 2010, 1990)
hood = st.selectbox("Neighborhood", neighborhoods)
rate = st.number_input("USD to INR Conversion Rate", 50.0, 150.0, 85.0)

if st.button("Predict Price"):
    row = defaults.copy()
    row['OverallQual'] = quality
    row['GrLivArea'] = area
    row['TotalBsmtSF'] = basement
    row['GarageCars'] = garage
    row['FullBath'] = bath
    row['YearBuilt'] = year

    for c in columns:
        if c.startswith('Neighborhood_'):
            row[c] = 0.0
    row['Neighborhood_' + hood] = 1.0

    X_new = pd.DataFrame([row])[columns]
    price = float(np.expm1(model.predict(X_new))[0])

    st.success(f"Predicted Price: ${price:,.0f}")
    st.info(f"Approx in rupees: ₹{price * rate:,.0f}")

