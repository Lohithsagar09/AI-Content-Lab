import streamlit as st
from user_auth import check_login, get_name_by_email

def show(switch_page):
    st.markdown("""
    <style>
    
    .login-title {
        color: #d2e3fc;
        font-size: 2rem;
        font-weight: bold;
        margin-bottom: 30px;
        letter-spacing: 0.9px;
        width:100%;
        text-align:center;
        display:block;
    }
    .stTextInput > div > input {
        max-width: 100px !important;
        min-width: 100px !important;
        margin: auto;
        background: rgba(240,244,255,0.11) !important;
        color: #e2ecf7 !important;
        border-radius: 18px !important;
        border: 1.5px solid #2259a433 !important;
        height: 2.3em !important;
        font-size: 1.08em !important;
        text-align:center;
    }
    .stTextInput > label {
        color: #d6e9f7 !important;
    }
    .stButton>button.login-btn {
        background-color: #1862af !important;
        color: #1862af !important;
        border-radius: 8px !important;
        padding: 12px 0 !important;
        font-size: 1.06rem !important;
        margin-top: 14px !important;
        font-weight: bold !important;
        letter-spacing:0.7px !important;
        box-shadow: 0 2px 16px #1f77b420;
        border: none !important;
        width: 100%;
    }
    .horizontal-signup-row {
        margin-top: 22px;
        display: flex;
        flex-direction: row;
        align-items: center;
        justify-content: center;
        gap: 12px;
    }
    .signup-btn {
        background-color: #1862af !important;
        color: #fff !important;
        font-size: 1.01rem !important;
        border-radius: 7px !important;
        padding: 8px 24px !important;
        font-weight: 500 !important;
        border: none !important;
        box-shadow: 0 2px 12px #2266ff18;
        cursor: pointer !important;
        transition: background 0.13s;
    }
    .signup-btn:hover {
        background-color: #1862af !important;
        color: #ffe27c !important;
    }
    </style>
    """, unsafe_allow_html=True)

    # Login form 
    st.markdown('<div class="login-title">User Login</div>', unsafe_allow_html=True) 

    user = st.text_input("Username", key="login_email", help="Enter your email")
    pwd = st.text_input("Password", type="password", key="login_password", help="Enter your password")
    login_btn = st.button("Login", key="login_btn", help="Authenticate", type="primary")

    if login_btn:
        if check_login(user, pwd):
            st.success("Logged in successfully!")
            st.session_state.logged_in = True
            st.session_state.email = user
            st.session_state.name = get_name_by_email(user)
            switch_page("main_app")
        else:
            st.error("Invalid credentials. Please try again.")

    st.markdown("""
    <div class="horizontal-signup-row">
        <span style="color:#addcff;font-size:1.05em;">New user?</span>
    </div>
    """, unsafe_allow_html=True)
    signup_clicked = st.button("Sign up", key="goto_signup_btn", help="Register as a new user")
    if signup_clicked:
        switch_page("signup")
    st.markdown("</div>", unsafe_allow_html=True)
