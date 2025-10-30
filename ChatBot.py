from langchain_groq import ChatGroq
import os
from dotenv import load_dotenv

#load the env file
load_dotenv()

#define the LLM
llm=ChatGroq(model="openai/gpt-oss-20b")

#send query to LLM
response=llm.invoke("who is Narendra Modi, share high level information in 10 lines")
#print response

print(response.content)