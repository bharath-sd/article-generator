import streamlit as st

from app import generate_title


st.title("Article Generator")
st.subheader("Please enter a topic of your interest")

topic = st.text_input("Topic", "")
language = st.selectbox(
    "Select Language",
    ["Auto","Telugu", "English", "Spanish", "French", "German", "Chinese"],
)
tone = st.selectbox(
    "Select Tone",
    ["Auto", "Informative", "Persuasive", "Entertaining", "Inspirational", "Humorous", "Casual", "Formal", "Funny"]
)

if topic:
    st.subheader("Generated Title")
    st.write(generate_title(topic, language, tone))
