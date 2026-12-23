import os
from apikey import apikey

import streamlit as st
from langchain_openai import ChatOpenAI
from langchain_core.prompts import PromptTemplate
from langchain_core.prompts import ChatPromptTemplate
os.environ["OPENAI_API_KEY"] = apikey

st.title("Article Generator")
st.subheader("Please enter a topic of your interest")
topic = st.text_input("Topic", "")

title_template = PromptTemplate(
    input_variables=["topic", 'language'],
    template="Create a title for an article on {topic} in {language}."
)
llm = ChatOpenAI(model = "gpt-6.1-terra")

if topic:
    title_prompt = title_template.format(topic=topic, language="Telugu")
    title_response = llm.invoke(title_prompt)
    st.subheader("Generated Title")
    st.write(title_response.content)

