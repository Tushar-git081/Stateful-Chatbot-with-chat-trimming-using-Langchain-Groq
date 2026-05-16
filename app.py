from langchain_core.messages import AIMessage, HumanMessage , SystemMessage, trim_messages
from langchain_groq import ChatGroq
from dotenv import load_dotenv
import streamlit as st

# Loading the api keys present in the .env file
load_dotenv()

# Setting the Groq model for output generation
llm = ChatGroq(model='llama-3.1-8b-instant')

# Streamlit Title
st.title("Stateful Chatbot With Chat Trimming")

# Create chat history only once
if "history" not in st.session_state:

    st.session_state.history = [
        SystemMessage(
            content="You are a helpful assistant. "
                    "Answer concisely in maximum 3 lines."
        )
    ]
# Remaining the previous Chats in UI
for msg in st.session_state.history:

    if isinstance(msg, HumanMessage):

        with st.chat_message("user"):
            st.write(msg.content)

    elif isinstance(msg, AIMessage):

        with st.chat_message("assistant"):
            st.write(msg.content)

# Function for user input and generates the output after trimming the messages by token length
def chat(user_input):
    st.session_state.history.append(HumanMessage(content=user_input))

    # Trim to last 1000 tokens before sending
    trimmed = trim_messages(
        st.session_state.history,
        max_tokens=1000,
        strategy="last",
        token_counter=llm,
        include_system=True,   
    )

    response = llm.invoke(trimmed)
    st.session_state.history.append(AIMessage(content=response.content))
    return response.content


user_input=st.chat_input('Enter your question')

if user_input:

    result= chat(user_input)

    # Display response
    st.subheader("Assistant Response")
    st.write(result)
