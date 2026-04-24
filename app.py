import streamlit as st
from langchain_community.llms import Ollama
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
import ollama



#langchain tracking
import os 
from dotenv import load_dotenv
load_dotenv()
os.environ["LANGCHAIN_API_KEY"] = os.getenv("LANGCHAIN_API_KEY")
os.environ["LANGCHAIN_TRACING_V2"] = "true"
os.environ["LANGCHAIN_PROJECT_NAME"] = os.getenv("LANGCHAIN_PROJECT_NAME")



#prompt template
prompt = ChatPromptTemplate.from_messages([
    ("system", "You are a helpful assistant that helps answer questions about the world."),
    ("user", "question: {question}")
])


#streamlit app
st.title("OLLAMA GEN AI APP")
input_text = st.text_input("come ask what you think:")


#ollama model
llm = Ollama(model="gemma:2b")
parser = StrOutputParser()

chain = prompt | llm | parser

if input_text:
    response = chain.invoke({"question": input_text})
    st.write(response)
