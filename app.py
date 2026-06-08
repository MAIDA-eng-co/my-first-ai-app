 
import streamlit as st
import json
st.title("My first AI App")
name=st.text_input("what is your name")
if name:
    st.write("hello",name)

age=st.text_input("your age")
if age:
    st.write("your age is", age,"years old")

options=[
    "Diploma",
    "Bachelors",
    "Master"
]
education= st.selectbox("choose your education level:",options)
st.write("You selected:",education)

options=[
    "IT",
    "HR",
    "Engineering"

]
specialization=st.selectbox("your specialization:",options)
st.write("You selected:",specialization)

if st.button("submit"):
    data={
        "name":name,
        "age":age,
        "education":education,
        "specialization":specialization
    }

    st.success("Data saved successfully!")

    st.json(data)
    with open("data.json","a") as f:
        f.write(json.dumps(data)+ "\n")