import streamlit as st
from groq import Groq

st.set_page_config(page_title="🤖 Ai_Interview_Assist")

st.title("🤖 AI INTERVIEW ASSISTANT")
st.caption("✨ Created by S. Dhanush Sri")

# 👤 Sidebar - My Profile
st.sidebar.title("📌 My Information")

with st.sidebar.expander("👤 My Profile", expanded=True):
    st.write("**Name:** S. Dhanush Sri")
    st.write("**Year:** Third Year")
    st.write("**College:** Sethu Institute of Technology")

    st.write("### 🙋 Self Introduction")
    st.write(
        "I am a B.Tech Artificial Intelligence and Data Science "
        "student interested in Generative AI, Machine Learning "
        "and developing AI-based applications."
    )

# 💡 Sidebar - Project Description
with st.sidebar.expander("💡 Project Description"):
    st.write(
        "AI Interview Assistant helps students prepare for "
        "technical interviews by generating questions based "
        "on their selected job role and difficulty level."
    )

# 💼 Job role selection
role = st.selectbox(
    "💼 Select Job Role",
    ["Python developer", "Java developer",
     "Data Analyst", "Full stack Developer"]
)

# 🎯 Difficulty selection
difficulty = st.selectbox(
    "🎯 Select Difficulty",
    ["Beginner", "Intermediate", "Advanced"]
)

# 🤖 Model selection
model = st.radio(
    "🤖 Select AI Model",
    [
        "OpenAI GPT-OSS 120B",
        "OpenAI GPT-OSS 20B",
        "Qwen 3.8 27B"
    ]
)

# Model names
if model == "OpenAI GPT-OSS 120B":
    model_name = "openai/gpt-oss-120b"

elif model == "OpenAI GPT-OSS 20B":
    model_name = "openai/gpt-oss-20b"

else:
    model_name = "qwen/qwen3.8-27b"

# 🔑 Groq API connection
key = st.secrets["GROQ_API_KEY"]
client = Groq(api_key=key)

# 📝 Prompt generation
prompt = (
    "Generate 5 interview questions for the role of "
    + role + " at " + difficulty + " difficulty level."
)

# 🚀 Generate response
if st.button("🚀 Generate Response"):

    with st.spinner("⏳ Generating interview questions..."):

        response = client.chat.completions.create(
            model=model_name,
            messages=[
                {
                    "role": "system",
                    "content": "You are a 10 Years experienced Technical Interviewer."
                },
                {
                    "role": "user",
                    "content": prompt
                }
            ],
            temperature=0.7,
            max_tokens=1000
        )

        output = response.choices[0].message.content

    st.success("✅ Interview Questions Generated Successfully!")

    st.subheader("📚 Generated Interview Questions")
    st.write(output)
