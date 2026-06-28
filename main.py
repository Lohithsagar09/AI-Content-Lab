import streamlit as st
import home
import login
import signup
import main_app

# === Custom CSS for styled top-right header button ===
st.markdown("""
    <style>
    /* Style header login/logout button for consistent look */
    div[data-testid="column"] > div > button[kind="secondary"], .stButton > button {
        background-color: #1862af !important;
        color: #fff !important;
        font-size: 1.08rem !important;
        border-radius: 9px !important;
        font-weight: bold !important;
        padding: 11px 34px !important;  /* Enough for word to stay horizontal */
        margin-top: 12px !important;
        margin-bottom: 10px !important;
        margin-right: 16px !important;
        box-shadow: 0 3px 14px #1f77b435;
        border: none !important;
        min-width: 90px !important;
        white-space: nowrap !important;
        transition: background 0.18s;
        letter-spacing: 0.03em;
    }
    div[data-testid="column"] > div > button[kind="secondary"]:hover,
    .stButton > button:hover {
        background-color: #0e3a5b !important;
        color: #fff !important;
    }
    </style>
""", unsafe_allow_html=True)

# Session state
if "logged_in" not in st.session_state:
    st.session_state.logged_in = False
if "email" not in st.session_state:
    st.session_state.email = ""
if "name" not in st.session_state:
    st.session_state.name = ""
if "current_page" not in st.session_state:
    st.session_state.current_page = "home"

def switch_page(page_name):
    st.session_state.current_page = page_name
    st.rerun()

# ---- right login/logout button ----
col1, col2 = st.columns([8, 2])  
with col1:
    pass  
with col2:
    # Center the button horizontally in the cell 
    st.markdown("<div style='display:flex;justify-content:flex-end;'>", unsafe_allow_html=True)
    if st.session_state.logged_in:
        if st.button("Logout", key="logout_btn"):
            st.session_state.logged_in = False
            st.session_state.email = ""
            st.session_state.name = ""
            st.session_state.current_page = "home"
            st.rerun()
    else:
        if st.button("Login", key="top_login_btn"):
            switch_page("login")
    st.markdown("</div>", unsafe_allow_html=True)

# ---- Page Router ----
if st.session_state.logged_in and st.session_state.current_page == "main_app":
    main_app.show()
elif st.session_state.current_page == "login":
    login.show(switch_page)
elif st.session_state.current_page == "signup":
    signup.show(switch_page)
else:
    home.show()
