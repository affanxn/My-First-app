import streamlit as st

st.title("Simple Calculator")

num1 = st.number_input("Enter first number", value=0.0)
num2 = st.number_input("Enter second number", value=0.0)
operation = st.selectbox("Operation", ["Add", "Subtract", "Multiply", "Divide"])

def calculate(a, b, op):
    if op == "Add":
        return a + b
    if op == "Subtract":
        return a - b
    if op == "Multiply":
        return a * b
    if op == "Divide":
        if b == 0:
            return "Error: Division by zero"
        return a / b

if st.button("Calculate"):
    result = calculate(num1, num2, operation)
    st.success(f"Result: {result}")
