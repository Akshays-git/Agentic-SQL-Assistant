import streamlit as st
from agents import sql_agent, visualisation_agent
import ollama
from dotenv import load_dotenv
import os
from PIL import Image
import io
from context import get_db_metadata

load_dotenv()

st.set_page_config(page_title="SQL Chatbot", layout='wide')
st.title("💬 SQL Chatbot with Visualization")

if "messages" not in st.session_state:
    st.session_state["messages"] = []

if "context" not in st.session_state:
    st.session_state["context"] = get_db_metadata()

for msg in st.session_state["messages"]:
    with st.chat_message(msg["role"]):
        if msg["role"] == "A-Image":
            st.image(Image.open(io.BytesIO(msg["content"])), caption="Generated Visualization")
        else:
            st.markdown(msg["content"])

if st.button("Visualise"):
    if st.session_state.get("messages"):
        last_response = st.session_state["messages"][-1]["content"]

        vis_request = f"""Generate a bar chart for the given data:

        User Query: {st.session_state["messages"][-2]["content"]}
        AI Response: {last_response}

        Extract meaningful numerical data and labels, and call the CreateBarChart function accordingly.
        """

        vis_response = visualisation_agent.run(vis_request)

        # Read and display the saved image
        image_path = "temp_img.png"
        if os.path.exists(image_path):
            with open(image_path, "rb") as img_file:
                image_bytes = img_file.read()

            st.session_state["messages"].append({"role": "A-Image", "content": image_bytes})
            os.remove(image_path)  # Clean up after display
            st.rerun()

user_query = st.chat_input("Ask Me a Question...")

if user_query:
    st.session_state["messages"].append({"role": "user", "content": user_query})

    with st.chat_message("user"):
        st.markdown(user_query)
    augmented_query = f""" Sample database Schema and rows
        {st.session_state["context"]}

        user query = {user_query}

    """
    response1 = sql_agent.run(augmented_query)
    query = response1.content

    response2 = ollama.chat(model="llama3.2:latest", messages=[
        {'role': 'system', 'content': f'You are a Helpful AI Assistant, You are given the response from AN agent as following {query}, you will use this and respond in a Human Like Manner'},
        {'role': 'user', 'content': f'{user_query}'}
    ])
    answer = response2['message']['content']
    with st.chat_message("assistant"):
        st.markdown(answer)
        st.session_state["messages"].append({"role": "assistant", "content": answer})

    st.rerun()
