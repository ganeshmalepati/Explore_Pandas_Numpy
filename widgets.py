import streamlit as st
import pandas as pd


st.title("Streamlit Text Input")
name = st.text_input("Enter Your Name: ")
if name:
    st.write(f"Hello, {name}!")

age = st.slider("Select your age",0, 100, 25)
st.write(f"Your age is {age}")

options = ["Python", "Java", "C++", "Golang"]
choice = st.selectbox("Chose Your Favorite Programming Language", options)
st.write(f"Your Fav Prog Language is {choice}")

data = {
    "Stock_Name": ["Tata_Gold", "Tata_Silver", "SilverBees", "Tata_Steel", "Vedanta", "NMDC", "LT_Foods", "Gail"],
    "Quantity": [720, 550, 75, 30, 15, 15, 3, 15],
    "Price": [12.4, 22.56, 219.5, 176, 550, 278.9, 456, 389]
}
df = pd.DataFrame(data)
st.write(df)

upload_file = st.file_uploader("Choose a csv file", type='csv')
if upload_file is not None:
    dff = pd.read_csv(upload_file)
    st.write(dff)


