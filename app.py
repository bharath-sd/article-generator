import os
from apikey import apikey, apikey_2

from langchain_openai import ChatOpenAI
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser


os.environ["OPENAI_API_KEY"] = apikey
os.environ["OPENAI_API_FREE_PUBLIC_KEY"] = apikey_2

# Define the language model and chain for generating titles
LLM = ChatOpenAI(model="gpt-6.1-terra", api_key=apikey)
LLM_2 = ChatOpenAI(model="gpt-5.4", api_key=apikey_2)
#TITLE_CHAIN = title_for_an_article | LLM

# Define prompt templates for generating article titles
title_for_an_article = PromptTemplate(
    input_variables=["topic", "language"],
    template="Create a title for an article on {topic} in {language}."
)


title_for_breaking_news = PromptTemplate(
    input_variables=["topic", "language", "tone"],
    template="Create a breaking news title for an article on {topic} in {language} with a {tone} tone."
)

looking_for_help = PromptTemplate(
    input_variables=["topic", "language", "tone"],
    template="Create a title for an article on {topic} in {language} with a {tone} tone that is looking for help."
)

article_from_title = PromptTemplate(
    input_variables=["title"],
    template="Create an article based on the title '{title}'"
)

#Define Chain for generating titles
chain_1_1 = title_for_an_article | LLM | StrOutputParser()
chain_1_2 = article_from_title | LLM_2 | StrOutputParser()

overall_chain = chain_1_1 | chain_1_2


def generate_title(topic: str, language: str, tone: str) -> str:
    response = overall_chain.invoke({"topic": topic, "language": language, "tone": tone, "title": topic})
    return response

