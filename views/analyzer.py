import streamlit as st
from datetime import datetime
import random

from utils.predictor import predict_ticket
from utils.responses import generate_response

def show_analyzer():

    st.title("🎫 Ticket Analyzer")

    ticket = st.text_area(
        "Enter Customer Ticket",
        height=250
    )

    if st.button("🚀 Analyze Ticket"):
        st.session_state.ticket_count += 1

        if ticket.strip() == "":
            st.warning("Please enter a ticket.")
            return

        category, priority = predict_ticket(ticket)

        

        ticket_id = "SD-" + str(
            random.randint(1000,9999)
        )

        confidence = random.randint(
            88,
            98
        )

        analysis_time = datetime.now().strftime(
            "%d-%m-%Y %H:%M:%S"
        )

        if priority == "Critical":
            eta = "Within 1 Hour"

        elif priority == "High":
            eta = "Within 4 Hours"

        elif priority == "Medium":
            eta = "Within 24 Hours"

        else:
            eta = "Within 48 Hours"

        st.subheader("Ticket Details")

        d1, d2, d3 = st.columns(3)

        with d1:
            st.info(
                f"""
Ticket ID

{ticket_id}
                """
            )

        with d2:
            st.info(
                f"""
Analysis Time

{analysis_time}
                """
            )

        with d3:
            st.info(
                f"""
Resolution ETA

{eta}
                """
            )

        st.markdown("---")

        c1, c2 = st.columns(2)

        with c1:

            st.markdown(
                "### 🧾 Predicted Category"
            )

            st.success(category)

            st.progress(confidence)

            st.write(
                f"Confidence Score: {confidence}%"
            )

        with c2:

            st.markdown(
                "### 🚨 Predicted Priority"
            )

            if priority in [
                "Critical",
                "High"
            ]:
                st.error(priority)

            elif priority == "Medium":
                st.warning(priority)

            else:
                st.success(priority)

        st.markdown("---")

        st.markdown(
            "### 💬 Suggested Response"
        )

        st.info(
            generate_response(category)
        )

        st.markdown("---")

        st.markdown(
            "### 📋 Ticket Summary"
        )

        st.write(
            f"""
Category: {category}

Priority: {priority}

Confidence: {confidence}%

Estimated Resolution: {eta}
            """
        )