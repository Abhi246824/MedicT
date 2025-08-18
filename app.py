# -*- coding: utf-8 -*-
"""
Created on Sun Dec 29 20:17:18 2024

@author: Avinash
"""

import os
import pickle
import streamlit as st
from streamlit_option_menu import option_menu
from auth import signup, login

# Page configuration
st.set_page_config(page_title="Health Assistant", layout="wide", page_icon="🧑‍⚕")

# Model directory
model_dir = os.path.join(os.getcwd(), "models")

# Load models
diabetes_model = pickle.load(open(f'{model_dir}/diabetes_model.sav', 'rb'))
heart_disease_model = pickle.load(open(f'{model_dir}/heart_disease_model.sav', 'rb'))
parkinsons_model = pickle.load(open(f'{model_dir}/parkinsons_model.sav', 'rb'))

# Session state for login
if 'logged_in' not in st.session_state:
    st.session_state['logged_in'] = False

# Sidebar navigation
st.sidebar.title("Welcome!")
if st.session_state['logged_in']:
    st.sidebar.success(f"Logged in as {st.session_state['username']}")
    selected = option_menu('Multiple Disease Prediction System',
                           ['Diabetes Prediction',
                            'Heart Disease Prediction',
                            'Parkinsons Prediction'],
                           menu_icon='hospital-fill',
                           icons=['activity', 'heart', 'person'],
                           default_index=0)
else:
    choice = st.sidebar.radio("Navigation", ["Login", "Signup"])

# Signup Page
if not st.session_state['logged_in'] and choice == "Signup":
    st.title("Create a New Account")
    with st.form("Signup Form"):
        username = st.text_input("Username")
        password = st.text_input("Password", type="password")
        confirm_password = st.text_input("Confirm Password", type="password")
        submitted = st.form_submit_button("Signup")

        if submitted:
            if password != confirm_password:
                st.error("Passwords do not match!")
            else:
                success = signup(username, password)
                if success:
                    st.success("Account created successfully! Please log in.")
                else:
                    st.error("Username already exists. Try a different one.")

# Login Page
elif not st.session_state['logged_in'] and choice == "Login":
    st.title("Login to Your Account")
    with st.form("Login Form"):
        username = st.text_input("Username")
        password = st.text_input("Password", type="password")
        submitted = st.form_submit_button("Login")

        if submitted:
            if login(username, password):
                st.session_state['logged_in'] = True
                st.session_state['username'] = username
                st.success(f"Welcome {username}!")
            else:
                st.error("Invalid username or password!")

# Disease Prediction Pages
if st.session_state['logged_in']:
    # Include your disease prediction logic here, similar to your original code
    if selected == 'Diabetes Prediction':
        st.title('Diabetes Prediction using ML')
        # Input fields and prediction logic here...
    elif selected == 'Heart Disease Prediction':
        st.title('Heart Disease Prediction using ML')
        # Input fields and prediction logic here...
    elif selected == 'Parkinsons Prediction':
        st.title("Parkinson's Disease Prediction using ML")
        # Input fields and prediction logic here...