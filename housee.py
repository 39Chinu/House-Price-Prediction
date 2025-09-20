import streamlit as st
import joblib
import numpy as np

model = joblib.load("chinu.pkl")
st.title("house price predictions")
st.divider()
st.write("lorem222")
st.divider()

bedrooms = st.number_input("number of bedrooms",min_value=0, value=0)
bathrooms = st.number_input("number of bathroooms",min_value=0, value=0)
condition = st.number_input("condition of house",min_value=0, value=0)
schools  =st.number_input("number of schools nearby",min_value=0, value=0)
living_area =st.number_input("size of living area",min_value=0, value=2000)
st.divider()
X = [[bedrooms,bathrooms,condition,schools,living_area]]
button = st.button("predict")
if button:
    X_array = np.array(X)
    prediction = model.predict(X_array)[0]
    st.write(f"price prediction is {prediction:,.2f}")
else:
    st.write("enter values")

