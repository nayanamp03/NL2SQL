import streamlit as st
import sqlite3

# Initialize Database
def init_db():
    conn = sqlite3.connect("users.db")
    c = conn.cursor()
    c.execute('''CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                username TEXT UNIQUE,
                email TEXT UNIQUE,
                password TEXT,
                is_admin BOOLEAN DEFAULT FALSE)''')
    conn.commit()
    conn.close()

# Register a new user
def register_user(username, email, password, is_admin=False):
    conn = sqlite3.connect("users.db")
    c = conn.cursor()
    try:
        # Insert user into the database
        c.execute("INSERT INTO users (username, email, password, is_admin) VALUES (?, ?, ?, ?)",
                  (username, email, password, is_admin))
        conn.commit()
        st.success(f"✅ User '{username}' registered successfully!")
    except sqlite3.IntegrityError as e:
        if "username" in str(e):
            st.error("❌ Username already exists. Please choose a different username.")
        elif "email" in str(e):
            st.error("❌ Email already registered. Use a different email.")
        else:
            st.error("❌ Error registering user. Please try again.")
    conn.close()

# Registration Page
def registration_page():
    st.title("📝 User Registration")

    # Input Fields
    username = st.text_input("Enter Username")
    email = st.text_input("Enter Email")
    password = st.text_input("Enter Password", type="password")
    is_admin = st.checkbox("Register as Admin")

    # Registration Button
    if st.button("Register"):
        if username and email and password:
            register_user(username, email, password, is_admin)
        else:
            st.error("❌ Please fill in all fields.")

    # Navigate to Login Page
    if st.button("Go to Login Page"):
        st.session_state.page = "login"

# Ensure the database is created
init_db()

if __name__ == "__main__":
    registration_page()
