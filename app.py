from langchain_openai import ChatOpenAI 
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.outPut_parsers import StrOutputParser

import streamlit as st
import os
from dotenv import load_dotenv

os.environ["OPENAI_API_KEY"]=os.getenv("OPENAI_API_KEY")
os.environ["LANGCHAIN_TRACING_V2"]="true"
os.environ["LANGCHAIN_API_KEY"]=os.getenv("LANGCHAIN_API_KEY")


#PROMPT TEMPLATE
prompt=ChatPromptTemplate.from_template(
    [
        ("system","You are a helpful assistant. plase response to the user queries")
        ("user","questions:{question}")
    ]
)
##sTREAMLIT framework
st.title("Langchain Demo With OPENAI API")
input_text=st.text_input("Enter your question here")


#llm
llm=ChatOpenAI(model_name="gpt-3.5-turbo",temperature=0.7)
output_parser=StrOutputParser()
chain==prompt|llm|output_parser

if input_text:
    st.write(chain.invoke({"question":input_text}))