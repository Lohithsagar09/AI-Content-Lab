import streamlit as st
from user_auth import save_user

def show(switch_page):
    col_spacer, col_main, col_spacer2 = st.columns([1, 3, 1])
    with col_main:
        # Centered heading using markdown and HTML
        st.markdown('<h1 style="text-align:center;">Signup</h1>', unsafe_allow_html=True)
        name = st.text_input("Full Name", key="signup_name")
        email = st.text_input("Email", key="signup_email")
        password = st.text_input("Password", type="password", key="signup_password")
        if st.button("Create Account", key="create_account_btn"):
            if name and email and password:
                if save_user(name, email, password):
                    st.success("Account created. Logging you in...")
                    st.session_state.logged_in = True
                    st.session_state.email = email
                    st.session_state.name = name
                    switch_page("main_app")
                else:
                    st.error("Email already exists!")
            else:
                st.error("Please enter name, email, and password.")
        if st.button("Back to Login", key="back_to_login_btn"):
            switch_page("login")
