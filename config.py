
# Import the os module to access environment variables
import os

# Import load_dotenv to read the .env file
from dotenv import load_dotenv
import streamlit as st
from streamlit.errors import StreamlitSecretNotFoundError

# Load environment variables from the .env file
load_dotenv()

# Read the Gemini API key from the environment
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

if not GEMINI_API_KEY:
    try:
        GEMINI_API_KEY = st.secrets.get("GEMINI_API_KEY")
    except StreamlitSecretNotFoundError:
        GEMINI_API_KEY = None

# Check whether the API key is available
if not GEMINI_API_KEY:
    raise ValueError(
        "GEMINI_API_KEY not found. Add it to .env locally or "
        "to Streamlit Cloud secrets."
    )
