import streamlit as st
import sqlite3
import time
import os

# Authenticate User
def authenticate_user(username, password):
    conn = sqlite3.connect("users.db")
    c = conn.cursor()
    c.execute("SELECT username, password, is_admin FROM users WHERE username=? AND password=?", (username, password))
    user = c.fetchone()
    conn.close()
    return user

# Redirect to app.py
def redirect_to_app():
    st.markdown("<script>window.open('/app', '_self')</script>", unsafe_allow_html=True)

# Login Page
def login_page():
    st.title("🔐 User Login")

    # User Input
    username = st.text_input("Enter Username")
    password = st.text_input("Enter Password", type="password")

    if st.button("Login"):
        user = authenticate_user(username, password)

        if user:
            st.session_state["user"] = user
            st.success(f"✅ Welcome back, {username}!")
            time.sleep(2)  # Delay for better UX
            os.system("streamlit run app.py")  # Launch app.py after login
        else:
            st.error("❌ Invalid credentials. Please try again.")

if __name__ == "__main__":
    login_page()
