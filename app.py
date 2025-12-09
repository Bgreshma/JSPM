import streamlit as st
import pickle
import numpy as np

# Load model
with open('lrmodel_sustainable.pkl', 'rb') as file:
    model = pickle.load(file)

st.title("Sustainability Checker!!")

carbon_emission = st.number_input("Carbon emissions amount:", min_value=0.0, format="%f")
energy_output = st.number_input("Enter the energy output generated:", min_value=0.0, format="%f")
renewability_index = st.number_input("Enter the renewability index values:", min_value=0.0, format="%f")
cost_efficiency = st.number_input("Enter cost efficiency value:", min_value=0.0, format="%f")

if st.button("Predict"):
    input_data = np.array([[carbon_emission, energy_output, renewability_index, cost_efficiency]])

    # Use the correct predict function
    prediction = model.predict(input_data)

    if prediction[0] == 1:
        st.success("Congrats, it is sustainable!")
    else:
        st.info("It is not sustainable, needs improvement.")
