import streamlit
import openai 
from dotenv import load_dotenv
import os

load_dotenv()

our_api_key= os.getenv("OPENAI_API_KEY")

client = openai.OpenAI(api_key=our_api_key)


# Page title
streamlit.set_page_config("MY AI ASSISTANT")

if "messages_history" not in streamlit.session_state:
    streamlit.session_state["messages_history"] = [
        {"role": "system", "content": "Youa are a helpfull assistant."}
    ]
    
streamlit.title("💬Chat with AI")

for message in streamlit.session_state["messages_history"][1:]:
    streamlit.chat_message(message["role"]).write(message["content"])
    
prompt= streamlit.chat_input("What do you want to ask?")

if prompt:
    
    streamlit.chat_message("user").write(prompt)
    streamlit.session_state["messages_history"].append(
        {"role": "user", "content": prompt}
    )
    
    response = client.chat.completions.create(
        model="gpt-4o",
        messages= streamlit.session_state["messages_history"]
    )
    
    reply = response.choices[0].message.content
    
    streamlit.chat_message("assistant").write(reply)
    
    streamlit.session_state["messages_history"].append(
        {"role": "assistant", "content": reply}
    )
    