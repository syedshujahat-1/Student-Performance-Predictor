import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns
import streamlit as st

from data_cleaner import DataCleaner, MAXIMUM
from ml_model import LABELS, compare
from rule_engine import RuleEngine

cleaner, engine = DataCleaner(), RuleEngine()
st.title("Smart Student Performance Predictor")
single, whole_class = st.tabs(["Single Student", "Whole Class (CSV)"])

with single:
    with st.form("student"):
        row = {"Student_ID": st.number_input("Student ID", min_value=1, value=1),
               "Name": st.text_input("Name", "Ali")}
        for col, top in MAXIMUM.items():
            row[col] = st.number_input(f"{col} (out of {top})", 0.0, float(top), top * 0.7)
        clicked = st.form_submit_button("Predict")
    if clicked:
        good, _ = cleaner.clean(pd.DataFrame([row]))
        student = cleaner.to_student(good.iloc[0])
        status, reason = engine.predict(student)
        box = {"Likely Pass": st.success, "At Risk": st.warning, "Likely Fail": st.error}
        box[status](f"{student.name}: {status}")
        st.write("Reason:", reason)
        st.write(f"Attendance: {student.attendance:.1f}%  |  Average: {student.average():.1f}%")

with whole_class:
    file = st.file_uploader("Upload class CSV", type="csv")
    if file:
        try:
            df, rejected = cleaner.clean(pd.read_csv(file))
        except (ValueError, UnicodeDecodeError) as error:  # includes an empty file
            st.error(f"Cannot read this file. {error}")
            st.stop()

        if len(rejected):
            st.warning(f"{len(rejected)} row(s) rejected. Correct them and upload again.")
            st.dataframe(rejected)
        if df.empty:
            st.error("No valid student records found.")
            st.stop()

        results = [engine.predict(cleaner.to_student(r)) for _, r in df.iterrows()]
        df["Prediction"] = [status for status, _ in results]
        df["Reason"] = [reason for _, reason in results]
        st.dataframe(df)
        st.download_button("Download results", df.to_csv(index=False),
                           "results.csv", "text/csv")

        fig, (left, right) = plt.subplots(1, 2, figsize=(10, 4))
        sns.countplot(data=df, x="Prediction", order=LABELS, ax=left)
        left.set_title("Students in each group")
        sns.barplot(data=df, x="Prediction", y="Attendance_%", order=LABELS,
                    errorbar=None, ax=right)
        right.set_title("Average attendance")
        st.pyplot(fig)
        plt.close(fig)

        st.subheader("Rules vs Decision Tree")
        if "Final_Result" not in df.columns:
            st.info("Add a Final_Result column to compare accuracy.")
        else:
            try:
                for name, value in compare(df).items():
                    st.write(name, "=", value if name == "Test students" else f"{value:.1%}")
            except ValueError as error:
                st.info(str(error))
