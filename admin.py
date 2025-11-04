import streamlit as st
import sqlite3
from registration import registration_page
from login import login_page

# Initialize Database
def init_db():
    conn = sqlite3.connect("users.db")
    c = conn.cursor()
    c.execute('''CREATE TABLE IF NOT EXISTS users (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    username TEXT UNIQUE,
                    password TEXT,
                    is_admin BOOLEAN DEFAULT FALSE)''')
    conn.commit()
    conn.close()

# Fetch All Users (For Admins Only)
def get_users():
    conn = sqlite3.connect("users.db")
    c = conn.cursor()
    c.execute("SELECT id, username, is_admin FROM users")
    users = c.fetchall()
    conn.close()
    return users

# Admin Dashboard
def main():
    st.set_page_config(page_title="Admin Dashboard", layout="wide")

    # Ensure Database Exists
    init_db()

    # Enhanced Sidebar with Styled Navigation
    st.sidebar.markdown(
        """
        <style>
            .sidebar-title {
                font-size: 24px;
                font-weight: bold;
                color: #4CAF50;
                text-align: center;
                margin-bottom: 20px;
            }
            .nav-button {
                padding: 10px 20px;
                border-radius: 12px;
                margin: 10px 0;
                background-color: #1E90FF;
                color: white;
                text-align: center;
                transition: background-color 0.3s;
            }
            .nav-button:hover {
                background-color: #4682B4;
            }
        </style>
        <div class="sidebar-title">🔍 Admin Navigation</div>
        """,
        unsafe_allow_html=True
    )

    # Styled Navigation Buttons
    if st.sidebar.button(" Home", key="dashboard"):
        st.session_state.page = "dashboard"

    if st.sidebar.button(" Registration Page", key="register"):
        st.session_state.page = "register"

    if st.sidebar.button(" Login Page", key="login"):
        st.session_state.page = "login"

    # Check Admin Access in Session
    if "user" not in st.session_state:
        st.session_state["user"] = None

    # Navigation Logic
    if st.session_state.get("page") == "dashboard":
        show_dashboard()

    elif st.session_state.get("page") == "register":
        registration_page()

    elif st.session_state.get("page") == "login":
        login_page()

    else:
        show_dashboard()  # Default Page

# Admin Dashboard Content – Access User Information
def show_dashboard():
    st.title("🛠️ SQL CONVERTER ")

    # Check Admin Privileges
    if st.session_state["user"] and st.session_state["user"][2]:  # is_admin is at index 2
        st.success("✅ Admin Access Granted")
        st.markdown("### 📋 **Registered Users**")
        
        users = get_users()
        for user in users:
            st.write(f"🆔 ID: {user[0]}, 👤 Username: {user[1]}, 🛡️ Admin: {user[2]}")

    else:
        st.warning("⚠️ Admin Access Required to View User Details")
        st.info("Please log in as an admin from the **Login Page**.")

    # Admin Access Message
    st.markdown("## 👋 Hiii Guys! Let's learn together...")

    st.markdown("""🚀 "In the ever-evolving world of technology, mastering coding and SQL opens doors to limitless possibilities—where every query shapes insights, every line of code builds the future, and every step of learning empowers you to design your destiny."
    """)
    st.markdown("""✨"We are excited to provide you with an advanced SQL Converter—designed to make your database queries easier and faster. We hope you enjoy using it and find it helpful!""")
   
    st.markdown("""
    - **User-Friendly Interface**: No SQL expertise required. Users can input plain English queries.  
    - **Efficiency & Speed**: Quickly converts complex natural language inputs into valid SQL queries.  
    - **Accuracy**: Uses advanced AI for precise query generation across multiple databases.  
    - **Flexibility**: Supports a wide range of SQL queries, including simple retrieval, joins, and aggregates.  
    - **Secure Access**: Role-based access for both users and admins.  
    - **Scalable**: Easily extendable to support multiple database systems (MySQL, PostgreSQL, etc.).  
    """)

if __name__ == "__main__":
    main()
