import streamlit as st
import pandas as pd
import pickle

# -------------------------------
# PAGE CONFIG
# -------------------------------
st.set_page_config(page_title="Intrusion Detection System", layout="wide")

st.title("🔐 Network Intrusion Detection System")
st.write("Detect whether network traffic is Normal or an Attack")

# -------------------------------
# LOAD MODEL + DATA
# -------------------------------
model = pickle.load(open("intrusion_model.pkl", "rb"))

# IMPORTANT: load dataset (same used for training)
data = pd.read_csv("your_cleaned_dataset.csv")  # <-- replace with your file

X = data.drop("labels", axis=1)
y = data["labels"]

# -------------------------------
# OPTION 1 — RANDOM SAMPLE TEST
# -------------------------------
st.header("Test Using Real Data")

if st.button("Test Random Network Traffic"):

    sample = X.sample(1)  # pick real row
    prediction = model.predict(sample)[0]

    st.write("### Sample Input Data")
    st.write(sample)

    if prediction == 0:
        st.success("🟢 Normal Traffic")
    else:
        st.error("🔴 Intrusion Detected")

# -------------------------------
# OPTION 2 — SELECT FROM DATA
# -------------------------------
st.header("Select Specific Record")

row_index = st.number_input("Enter Row Index", 0, len(X)-1, 0)

if st.button("Test Selected Record"):

    sample = X.iloc[[row_index]]
    prediction = model.predict(sample)[0]

    st.write("### Selected Input Data")
    st.write(sample)

    if prediction == 0:
        st.success("🟢 Normal Traffic")
    else:
        st.error("🔴 Intrusion Detected")