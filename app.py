import streamlit as st
import json
import os
from pathlib import Path

# Must be the first Streamlit command
st.set_page_config(
    page_title="DevPulse Analytics",
    page_icon="⚡",
    layout="wide",
    initial_sidebar_state="collapsed"
)

from utils.auth import check_auth, get_current_user
from utils.styles import inject_global_styles

inject_global_styles()

# Initialize session state
if "authenticated" not in st.session_state:
    st.session_state.authenticated = False
if "current_user" not in st.session_state:
    st.session_state.current_user = None
if "page" not in st.session_state:
    st.session_state.page = "signin"

# Route to pages
if not st.session_state.authenticated:
    if st.session_state.page == "signup":
        from pages.signup import show_signup
        show_signup()
    else:
        from pages.signin import show_signin
        show_signin()
else:
    from pages.dashboard import show_dashboard
    show_dashboard()
