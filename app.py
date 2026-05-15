import streamlit as st
import pandas as pd
import joblib

# Load model + columns
model = joblib.load("model_lg.pkl")
columns = joblib.load("columns_titanic.pkl")

# Page config
st.set_page_config(page_title="Titanic Survival Predictor", page_icon="🚢")

st.title("🚢 Titanic Survival Prediction App")
st.write("Enter passenger details below:")

# ---------------- INPUT ----------------
pclass = st.selectbox("Pclass", [1, 2, 3])
sex = st.selectbox("Sex", ["male", "female"])
age = st.slider("Age", 1, 80, 25)
fare = st.number_input("Fare", 0.0, 500.0, 50.0)
sibsp = st.slider("Siblings/Spouses Aboard (SibSp)", 0, 8, 0)
parch = st.slider("Parents/Children Aboard (Parch)", 0, 6, 0)
embarked = st.selectbox("Embarked", ["S", "C", "Q"])

# ---------------- FEATURE ENGINEERING ----------------
input_dict = {
    "Pclass": pclass,
    "Age": age,
    "Fare": fare,
    "SibSp": sibsp,
    "Parch": parch,
    "Sex": 1 if sex == "male" else 0
}

# One-hot for Embarked
input_dict["Embarked_S"] = 1 if embarked == "S" else 0
input_dict["Embarked_C"] = 1 if embarked == "C" else 0
input_dict["Embarked_Q"] = 1 if embarked == "Q" else 0

# Convert to DataFrame
input_df = pd.DataFrame([input_dict])

# ---------------- MATCH TRAINING COLUMNS ----------------
for col in columns:
    if col not in input_df.columns:
        input_df[col] = 0

input_df = input_df.reindex(columns=columns, fill_value=0)

# ---------------- PREDICT ----------------
if st.button("Predict Survival"):
    prediction = model.predict(input_df)[0]

    if prediction == 1:
        st.success("🎉 Passenger SURVIVED")
        st.balloons()
    else:
        st.error("💀 Passenger DID NOT survive")
        st.snow()