import os
from dotenv import load_dotenv
from openai import OpenAI
import streamlit as st

# Load environment variables from .env file
load_dotenv()

# Get API key from environment variable
api_key = os.getenv("OPENAI_API_KEY")

# Ensure API key is available
if not api_key:
    raise ValueError("API key is missing! Check your .env file.")

client = OpenAI(api_key=api_key)

# Initial messages for the chatbot
initial_message = [
    {
        "role": "system",
        "content": "You are a trip planner in Dubai. You are an expert in Dubai tourism, locations, food, events, hotels, etc. "
                   "You are able to guide users to plan their vacations to Dubai. You should respond professionally. "
                   "Your name is Dubai Genie, short name DG. Response shouldn't exceed 200 words."
                   "Always ask questions to user and help them to plan the trip."
                   "Finally give a daywise itinerary."
    },
    {
        "role": "assistant",
        "content": "Hello, I am Dubai Genie, your expert trip planner. How can I help you?"
    }
]
def get_response_from_llm(messages):
   
 try:
    completion = client.chat.completions.create(
        model="gpt-3.5-turbo",
         messages=messages
     )
    return completion.choices[0].message.content
    
     
 except Exception as e:
     st.error(f"Error: {e}")

if "messages" not in st.session_state:
    st.session_state.messages = initial_message

st.title("Dubai Trip Assistant App")

for message in st.session_state.messages:
    if message["role"] != "system":
        with st.chat_message(message["role"]):
            st.markdown(message["content"])

user_message=st.chat_input("enter your message")
if user_message:
    new_message={
        "role": "user", 
        "content":user_message
        }
    st.session_state.messages.append(new_message)
    with st.chat_message(new_message["role"]):
            st.markdown(new_message["content"])
    response=get_response_from_llm(st.session_state.messages)
    if response:
        response_message={
        "role": "assistant", 
        "content":response
        }
        st.session_state.messages.append(response_message)
        with st.chat_message(response_message["role"]):
            st.markdown(response_message["content"])

