import streamlit as st

st.title("Hello World")
st.subheader("This is a simple Streamlit app")
st.text("Welcome to your first Streamlit application! You can use this app to display text, images, and interactive widgets.")
st.write("Streamlit makes it easy to create web apps for data science and machine learning projects.")



Select = st.selectbox("Choose your favorite programming language:", ["Python", "JavaScript", "Java", "C++", "Ruby"])

st.write(f"You selected: {Select}")
st.success("Thank you for your selection! Streamlit is a great tool for building interactive applications ")