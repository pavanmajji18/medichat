import os
import streamlit as st

# Retrieve API key from Streamlit secrets (local or cloud) or environment variables
EURI_API_KEY = st.secrets.get("EURI_API_KEY") or os.environ.get("EURI_API_KEY")