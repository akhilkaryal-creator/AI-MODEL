import streamlit as st
import pickle
import pandas as pd
model=pickle.load(open('tip_model.pkl','rb'))
st.title("Tip prediction app")
total_bill=st.number_input("Total bill")
size= st.number_input("size ")
sex=st.selectbox("Sex", ["Male", "Female"])
smoker=st.selectbox("Smoker", ["Yes", "No"])
day=st.selectbox("Day", ["Thur", "Fri", "Sat", "sunday"])
time=st.selectbox("Time", ["Lunch", "Dinner"])
input_data=pd.DataFrame({
    "total_bill": [total_bill],
    "size": [size],
    "sex": [sex],
    "smoker": [smoker],
    "day": [day],
    "time": [time]
})
if st.button("Predict Tip"):
    prediction=model.predict(input_data)
    st.success(f"Predicted Tip: {prediction[0]:.2f}")