from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_community.llms import ollama
import streamlit as st
import os
from dotenv import load_dotenv

load_dotenv()

##os.environ["OLLAMA_API_KEY"] = os.getenv("OLLAMA_API_KEY")
os.environ["Langchain_Tracing_V2"] = "true"
##os.environ["Langchain_API_KEY"] = os.getenv("Langchain_API_KEY")

## Prompt Template
prompt = ChatPromptTemplate.from_messages([
    ("system", "You are a helpful assistant."),
    ("user", "{input}")
])

## Streamlit framework

st.title('Ollama Chatbot')
input_text = st.text_input("You: ", "Hello, how are you?")

llm = ollama.Ollama(model="llama2")
output_parser = StrOutputParser()
chain = prompt | llm | output_parser

if input_text:
    st.write("Bot: " + chain.invoke({"input": input_text}))
