import streamlit as st


def show_home():

    st.markdown("""
    <div class='hero-card'>
        <h1>SmartDesk AI</h1>
        <h3>Support Ticket Intelligence Platform</h3>
        <p>
        Automatically classify, prioritize and manage support tickets
        using Machine Learning and Natural Language Processing.
        </p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("## Platform Overview")

    col1,col2,col3,col4 = st.columns(4)

    with col1:
        st.markdown("""
        <div class='metric-card'>
            <h3>Tickets</h3>
            <h1>8469</h1>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown("""
        <div class='metric-card'>
            <h3>Categories</h3>
            <h1>5</h1>
        </div>
        """, unsafe_allow_html=True)

    with col3:
        st.markdown("""
        <div class='metric-card'>
            <h3>Priorities</h3>
            <h1>4</h1>
        </div>
        """, unsafe_allow_html=True)

    with col4:
        st.markdown("""
        <div class='metric-card'>
            <h3>Models</h3>
            <h1>2</h1>
        </div>
        """, unsafe_allow_html=True)

    st.write("")
    st.write("")

    st.markdown("## Key Features")

    c1,c2,c3 = st.columns(3)

    with c1:
        st.markdown("""
        <div class='feature-card'>
            <h2>Ticket Classification</h2>
            <p>
            Automatically classify customer support tickets into categories.
            </p>
        </div>
        """, unsafe_allow_html=True)

    with c2:
        st.markdown("""
        <div class='feature-card'>
            <h2>Priority Prediction</h2>
            <p>
            Predict urgency levels and route tickets efficiently.
            </p>
        </div>
        """, unsafe_allow_html=True)

    with c3:
        st.markdown("""
        <div class='feature-card'>
            <h2>Analytics Dashboard</h2>
            <p>
            Monitor trends, performance and support operations.
            </p>
        </div>
        """, unsafe_allow_html=True)

    st.write("")
    st.write("")

    st.info(
        "SmartDesk AI improves support efficiency through automated ticket intelligence."
    )