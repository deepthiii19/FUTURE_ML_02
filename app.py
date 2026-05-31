
import streamlit as st



from views.home import show_home
from views.analyzer import show_analyzer
from views.dashboard import show_dashboard
from views.bulk_upload import show_bulk_upload

# ======================================
# PAGE CONFIG
# ======================================

st.set_page_config(
    page_title="SmartDesk",
    page_icon="🎯",
    layout="wide"
)
if "ticket_count" not in st.session_state:
    st.session_state.ticket_count = 0
    
if "recent_tickets" not in st.session_state:
    st.session_state.recent_tickets = []
# ======================================
# THEMES
# ======================================

theme = st.sidebar.selectbox(
    "Theme",
    [
        "Midnight",
        "Ocean",
        "Emerald",
        "Slate"
    ]
)

if theme == "Midnight":
    bg = """
    background: linear-gradient(
        135deg,
        #020617,
        #0f172a,
        #111827
    );
    """

elif theme == "Ocean":
    bg = """
    background: linear-gradient(
        135deg,
        #001F3F,
        #003566,
        #00509D
    );
    """

elif theme == "Emerald":
    bg = """
    background: linear-gradient(
        135deg,
        #022C22,
        #064E3B,
        #065F46
    );
    """

else:
    bg = """
    background: linear-gradient(
        135deg,
        #111827,
        #1F2937,
        #374151
    );
    """

# ======================================
# CSS
# ======================================

st.markdown(f"""
<style>

#MainMenu {{
visibility:hidden;
}}

header {{
visibility:hidden;
}}

footer {{
visibility:hidden;
}}

.stApp {{
{bg}
}}

[data-testid="stSidebar"] {{
background:#0B1120;
border-right:1px solid #1E293B;
padding-top:20px;
}}

[data-testid="stSidebar"] * {{
font-family:'Segoe UI',sans-serif !important;
}}

section[data-testid="stSidebar"] label {{
font-size:18px !important;
font-weight:600 !important;
}}

div[role="radiogroup"] {{
gap:16px !important;
}}

div[role="radiogroup"] > label {{
padding-top:12px !important;
padding-bottom:12px !important;
border-radius:12px;
}}

.hero-card {{
background:linear-gradient(
135deg,
#2563eb,
#4f46e5
);
padding:50px;
border-radius:30px;
color:white;
text-align:center;
box-shadow:0px 0px 30px rgba(37,99,235,.25);
}}

.metric-card {{
background:#111827;
padding:25px;
border-radius:20px;
border:1px solid #374151;
}}

.feature-card {{
background:rgba(255,255,255,0.05);
backdrop-filter:blur(12px);
padding:25px;
border-radius:20px;
border:1px solid rgba(255,255,255,0.08);
}}

.feature-card h2 {{
font-size:26px !important;
margin-bottom:10px;
}}

.feature-card p {{
font-size:15px !important;
color:#CBD5E1;
}}

.stButton > button {{
width:100%;
height:55px;
border-radius:15px;
border:none;
font-size:18px;
font-weight:600;
}}

</style>
""", unsafe_allow_html=True)

# ======================================
# SIDEBAR
# ======================================

st.sidebar.markdown(
"""
<h1 style="
font-size:34px;
font-weight:700;
margin-bottom:0px;
">
🎯 SmartDesk
</h1>

<p style="
font-size:13px;
color:#94A3B8;
margin-top:-5px;
">
AI Support Platform
</p>
""",
unsafe_allow_html=True
)

st.sidebar.markdown("---")

st.sidebar.markdown(
"""
<p style="
font-size:12px;
letter-spacing:2px;
font-weight:700;
color:#64748B;
">
NAVIGATION
</p>
""",
unsafe_allow_html=True
)

page = st.sidebar.radio(
    "",
    [
        "Home",
        "Ticket Analyzer",
        "Dashboard",
        "Bulk Upload"
    ]
)

st.sidebar.markdown("---")

st.sidebar.markdown(
"""
<p style="
font-size:12px;
letter-spacing:2px;
font-weight:700;
color:#64748B;
">
SYSTEM
</p>
""",
unsafe_allow_html=True
)

st.sidebar.info(
    "Hybrid NLP + Machine Learning Support System"
)

st.sidebar.markdown("---")
st.sidebar.metric(
    "Tickets Analyzed",
    st.session_state.ticket_count
)
st.sidebar.markdown("---")

st.sidebar.subheader(
    "Recent Activity"
)

for item in st.session_state.recent_tickets:

    st.sidebar.write(
        f"""
**{item['category']}**

Priority: {item['priority']}
        """
    )
st.sidebar.caption("Version 1.0")

# ======================================
# ROUTING
# ======================================

if page == "Home":
    show_home()

elif page == "Ticket Analyzer":
    show_analyzer()

elif page == "Dashboard":
    show_dashboard()

elif page == "Bulk Upload":
    show_bulk_upload()