import streamlit as st
from agents import sql_agent, visualisation_agent
from dotenv import load_dotenv
import os
from PIL import Image
import io

load_dotenv()

st.set_page_config(page_title="SQL Chatbot", layout='wide')
st.title("💬 SQL Chatbot with Visualization")

if "messages" not in st.session_state:
    st.session_state["messages"] = []

for msg in st.session_state["messages"]:
    with st.chat_message(msg["role"]):
        if msg["role"] == "A-Image":
            # with st.chat_message('assistant', avatar="📊"):
            st.image(Image.open(io.BytesIO(msg["content"])), caption="Generated Visualization")
        else:
            st.markdown(msg["content"])

user_query = st.chat_input("Ask Me a Question...")

if user_query:
    st.session_state["messages"].append({"role": "user", "content": user_query})

    with st.chat_message("user"):
        st.markdown(user_query)

    response1 = sql_agent.run(user_query)
    query = response1.content
    response2 = visualisation_agent.run(query)

    with st.chat_message("assistant"):
        st.markdown(response2.content)
        st.session_state["messages"].append({"role": "assistant", "content": response2.content})

    image_path = "temp_img.png"

    if os.path.exists(image_path):
        with open(image_path, "rb") as img_file:
            image_bytes = img_file.read()

        st.session_state["messages"].append({"role": "A-Image", "content": image_bytes})
        os.remove(image_path)

    st.rerun()
