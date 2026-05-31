import streamlit as st
import pandas as pd
import plotly.express as px

df = pd.read_csv("data/customer_support_tickets.csv")

print(df.columns)
def show_dashboard():

    st.title("📊 Dashboard")

    df = pd.read_csv(
        "data/customer_support_tickets.csv"
    )

    c1, c2, c3 = st.columns(3)

    c1.metric(
        "Total Tickets",
        len(df)
    )

    c2.metric(
        "Categories",
        df["Ticket Type"].nunique()
    )

    c3.metric(
        "Priorities",
        df["Ticket Priority"].nunique()
    )

    st.markdown("---")

    st.subheader(
        "Ticket Categories"
    )

    pie = px.pie(
        df,
        names="Ticket Type"
    )

    st.plotly_chart(
        pie,
        use_container_width=True
    )

    st.subheader(
        "Priority Distribution"
    )

    priority_counts = (
        df["Ticket Priority"]
        .value_counts()
        .reset_index()
    )

    bar = px.bar(
        priority_counts,
        x="Ticket Priority",
        y="count"
    )

    st.plotly_chart(
        bar,
        use_container_width=True
    )
    st.markdown("---")

st.subheader("Smart Insights")

i1, i2, i3 = st.columns(3)

with i1:
    st.success(
        f"""
Most Common Category

{df['Ticket Type'].mode()[0]}
        """
    )

with i2:
    st.warning(
        f"""
Most Common Priority

{df['Ticket Priority'].mode()[0]}
        """
    )

with i3:
    avg_rating = round(
        df["Customer Satisfaction Rating"]
        .fillna(0)
        .mean(),
        2
    )

    st.info(
        f"""
Average Rating

{avg_rating}
        """
    )
    report = f"""
SMARTDESK REPORT

Total Tickets:
{len(df)}

Categories:
{df['Ticket Type'].nunique()}

Priorities:
{df['Ticket Priority'].nunique()}

Most Common Category:
{df['Ticket Type'].mode()[0]}

Most Common Priority:
{df['Ticket Priority'].mode()[0]}
"""

st.download_button(
    "Download Report",
    report,
    "smartdesk_report.txt"
)