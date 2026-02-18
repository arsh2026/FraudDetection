import streamlit as st
import pandas as pd
import joblib

model=joblib.load(r"c:\Users\pawar\OneDrive\Desktop\Projects\OpenCV\Fraud Detection System\fraud_detection_model.pkl")
st.title("Fraud Detection Prediction")
st.markdown("Please enter the transaction details and use the predict button")

st.divider()

trasaction_type = st.selectbox("Transaction Type",["PAYMENT","TRANSFER","CASH_OUT","DEBIT","CASH_IN"])
amount = st.number_input("Amount",min_value=0.0,value=1000.0)
oldbalanceOrg = st.number_input("Old balance (sender)",min_value=0.0,value=1000.0)
newbalanceOrig = st.number_input("New balance (sender)",min_value=0.0,value=1000.0)
oldbalanceDest = st.number_input("Old balance (receiver)",min_value=0.0,value=1000.0)
newbalanceDest = st.number_input("new balance (receiver)",min_value=0.0,value=1000.0)

if st.button("Predict"):
    input_data=pd.DataFrame([{
        "type":trasaction_type,
        "amount":amount,
        "oldbalanceOrg":oldbalanceOrg,
        "newbalanceOrig":newbalanceOrig,
        "oldbalanceDest":oldbalanceDest,
        "newbalanceDest":newbalanceDest
    }])

    prediction=model.predict(input_data)[0]

    st.subheader(f"Prediction : '{int(prediction)}'")

    if prediction==1:
        st.error("This transaction can be fraud")
    else:
        st.success("This transaction is not fraud")


# python -m streamlit run fraud_detection.py
