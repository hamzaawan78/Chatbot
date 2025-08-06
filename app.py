import streamlit as st
st.title("Gemini Chatbot")
name = st.text_input("Ask The Qeustion", "Type here...")
st.sidebar.header('Chatbot')


if st.button("send ballons"):
    st.balloons()