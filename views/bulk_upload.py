import streamlit as st
import pandas as pd

from utils.predictor import predict_ticket

def show_bulk_upload():

    st.title("📁 Bulk Ticket Analyzer")

    uploaded_file = st.file_uploader(
        "Upload CSV",
        type=["csv"]
    )

    if uploaded_file is not None:

        df = pd.read_csv(
            uploaded_file
        )

        st.dataframe(
            df.head()
        )

        column = st.selectbox(
            "Select Ticket Column",
            df.columns
        )

        if st.button("Analyze All"):

            categories = []
            priorities = []

            for text in df[column]:

                category, priority = (
                    predict_ticket(
                        str(text)
                    )
                )

                categories.append(
                    category
                )

                priorities.append(
                    priority
                )

            df["Predicted Category"] = (
                categories
            )

            df["Predicted Priority"] = (
                priorities
            )

            st.success(
                "Analysis Complete"
            )

            st.dataframe(
                df.head()
            )

            csv = df.to_csv(
                index=False
            ).encode("utf-8")

            st.download_button(
                "⬇ Download Results",
                csv,
                "analyzed_tickets.csv",
                "text/csv"
            )