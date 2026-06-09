import streamlit as st
import json

st.title("Smart Chatbot")

if "messages" not in st.session_state:
    st.session_state.messages=[]

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.write(message["content"])

user_message= st.chat_input("write a message....")

if user_message:
    st.session_state.messages.append(
        {"role":"user", "content": user_message}
    )

    with st.chat_message("user"):
        st.write(user_message)

    if user_message.lower()in ["hello","hi"]:
       bot_reply="hi , how i can help you"
    elif user_message.lower()=="program":
            bot_reply="Program is code to do task ..."

    elif user_message.lower()=="python":
            bot_reply="Python is programming language ..."

    elif user_message.lower()=="what your name":
            bot_reply="I am a smart chatbot ..."
    else:
            bot_reply="Do you have other quetions?"

    st.session_state.messages.append(
        {"role":"assistant", "content":bot_reply}
            )

    with st.chat_message("assistant"):
         st.write(bot_reply)

    if st.button("Save chat"):
        with open("chat_history.json","w",encoding="utf-8") as file:
         json.dump(
              st.session_state.messages,
              file,
              ensure_ascii=False,
              indent=4
         )
        st.success("It Save")