import streamlit as st
import pandas as pd
from datetime import date
import os

st.set_page_config(page_title="Daily Learning Tracker", layout="centered")

FILE_PATH = "learning_log.csv"

# -------- Load Saved Data --------
def load_data():
    if os.path.exists(FILE_PATH):
        return pd.read_csv(FILE_PATH)
    else:
        return pd.DataFrame(columns=["Date", "Tech", "Topic", "Concept", "Completion", "Notes"])

# -------- Save Data --------
def save_data(df):
    df.to_csv(FILE_PATH, index=False)

# Load existing data
df = load_data()

st.title("📘 Daily Learning Tracker")
st.write("Track your daily learning topics, concepts, and progress with persistent storage.")

st.subheader("📝 Add Today's Learning")

with st.form("learning_form", clear_on_submit=True):
    learning_date = st.date_input("Date", value=date.today())
    tech_stack = st.text_input("Technology / Programming Language")
    topic = st.text_input("Topic / Chapter")
    concept = st.text_input("Concept or Sub-topic Covered")
    progress = st.slider("Completion Percentage (%)", 0, 100, 0)
    notes = st.text_area("Additional Notes (Optional)")
    
    submitted = st.form_submit_button("Add Entry")

    if submitted:
        new_row = {
            "Date": str(learning_date),
            "Tech": tech_stack,
            "Topic": topic,
            "Concept": concept,
            "Completion": progress,
            "Notes": notes
        }
        df = pd.concat([df, pd.DataFrame([new_row])], ignore_index=True)
        save_data(df)
        st.success("✅ Entry added and saved permanently!")

# -------- Display Log --------
st.subheader("📊 Learning Progress Log")

if len(df) > 0:
    st.dataframe(df, use_container_width=True)

    csv = df.to_csv(index=False).encode("utf-8")
    st.download_button("⬇️ Download CSV", csv, "learning_log.csv", "text/csv")
else:
    st.info("No data found. Start adding your learning activities!")

# -------- Summary Section --------
st.subheader("📈 Progress Summary by Technology")

if len(df) > 0:
    summary = df.groupby("Tech")["Completion"].mean().reset_index()
    st.dataframe(summary)
