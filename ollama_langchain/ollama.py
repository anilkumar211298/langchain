from langchain_ollama import OllamaLLM
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

import streamlit as st
import os
from dotenv import load_dotenv


os.environ["LANGCHAIN_TRACING_V2"]="true"


load_dotenv()

#PROMPT TEMPLATE
from langchain_core.prompts import ChatPromptTemplate

prompt = ChatPromptTemplate.from_messages([
    ("system", "You are a helpful assistant. Please respond to the user queries."),
    ("user", "question: {question}")
])

##sTREAMLIT framework
st.title("Langchain Demo With LLAMA2 API")
input_text=st.text_input("Enter your question here")


#ollama LLAma2 LLm
llm=OllamaLLM(model="tinyllama")
output_parser=StrOutputParser()
chain=prompt|llm|output_parser

if input_text:
    st.write(chain.invoke({"question":input_text}))