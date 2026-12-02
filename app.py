import streamlit as st
from groq import Groq
st.set_page_config(page_title="AI_Interview_assist")
st.title("AI_Interview_assist")
st.caption("Created By SUNDAR S")
role=st.selectbox("job role",["Python Developer","Java Developer","Data Analyst","Full Stack Developer"])
