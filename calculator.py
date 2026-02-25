import streamlit as st

from datetime import date

st.set_page_config(page_title="Calculator", layout="centered")
st.title("Calculator")



st.subheader ("Quick And Easy For Daily Use")

num1 = st.number_input("Enter First Number: ")
operation = st.selectbox("Select operation: ", ["+", "-", "*", "/"])
num2 = st.number_input("Enter Second Number: ")
    

if st.button("Calculate"):
        if operation == "+":
            result = num1+num2
        elif operation == "-":
            result = num1-num2    
        elif operation == "*":
            result = num1*num2
        elif operation == "/":
            result = num1/num2

            if num2 !=0:
                result = num1/num2        
            else: 
                result = "Cannot divide by zero "

        st.success (f"Result: {result}")     



