import streamlit as st
from groq import Groq
st.set_page_config(page_title="AI_Interview_assist")
st.title("AI_Interview_assist")
st.caption("Created By SUNDAR S")
role=st.selectbox("job role",["Python Developer","Java Developer","Data Analyst","Full Stack Developer"])
key=st.secrets["GROQ_API_KEY"]
client=Groq(api_key=key)
prompt="Generate 5 interviews questions for the role "+role
if st.button("Generate Response"):
 response=client.chat.completions.create(model="openai/gpt-oss-120b",
                                      messages=[
                                            {
                                                "role":"system",
                                                "content":"you are a 10 years experienced Technical interviewer"
                                            },
                                            {
                                                "role":"user",
                                                "content":prompt
                                            }
                                        ],
temperature=0.7,
max_tokens=1000)
 output=response.choices[0].message.content
 st.write(output)
