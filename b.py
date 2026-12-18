
import streamlit as st
import math

st.set_page_config(
    page_title="CalcPro",
    page_icon="🧮",
    layout="centered"
)

st.title("🧮 CalcPro")
st.subheader("Your Smart Calculation Assistant")

st.write("Perform quick and accurate calculations.")

if "history" not in st.session_state:
    st.session_state.history = []

st.divider()

num1 = st.number_input("Enter First Number", value=0.0)
num2 = st.number_input("Enter Second Number", value=0.0)

operation = st.selectbox(
    "Choose Calculation",
    [
        "Addition (+)",
        "Subtraction (-)",
        "Multiplication (×)",
        "Division (÷)",
        "Power (^)",
        "Modulus (%)"
    ]
)

if st.button("Calculate 🚀", use_container_width=True):

    result = None

    if operation == "Addition (+)":
        result = num1 + num2

    elif operation == "Subtraction (-)":
        result = num1 - num2

    elif operation == "Multiplication (×)":
        result = num1 * num2

    elif operation == "Division (÷)":
        if num2 != 0:
            result = num1 / num2
        else:
            st.error("Cannot divide by zero!")

    elif operation == "Power (^)":
        result = num1 ** num2

    elif operation == "Modulus (%)":
        if num2 != 0:
            result = num1 % num2
        else:
            st.error("Cannot calculate modulus with zero!")

    if result is not None:
        st.success(f"Result: {result}")
        st.session_state.history.append(
            f"{num1} {operation} {num2} = {result}"
        )

st.divider()

st.subheader("📜 Calculation History")

if st.session_state.history:
    for item in reversed(st.session_state.history):
        st.write("•", item)

    if st.button("Clear History"):
        st.session_state.history = []
        st.rerun()
else:
    st.info("No calculations yet.")

st.caption("CalcPro | Built with Python and Streamlit")
