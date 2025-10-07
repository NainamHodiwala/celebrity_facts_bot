import streamlit as st
import random
from celebrity_facts import fetch_celebrity_facts

# Set page configuration
st.set_page_config(
    page_title="Celebrity Facts Bot",
    page_icon="⭐",
    layout="centered",
    initial_sidebar_state="expanded"
)

# Custom CSS for refined styling
st.markdown("""
    <style>
    /* Main container */
    .main {
        background-color: #f4f7fa;
        padding: 15px;
        border-radius: 8px;
        max-width: 800px;
        margin: auto;
    }
    /* Input field */
    .stTextInput > div > div > input {
        border: 2px solid #3498db;
        border-radius: 6px;
        padding: 8px;
        font-size: 15px;
    }
    /* Button styling */
    .stButton > button {
        background-color: #3498db;
        color: white;
        border-radius: 6px;
        padding: 8px 16px;
        font-size: 14px;
        font-weight: bold;
        margin: 5px;
        transition: background-color 0.2s;
    }
    .stButton > button:hover {
        background-color: #2980b9;
    }
    /* Clear button */
    .clear-button > button {
        background-color: #e74c3c;
    }
    .clear-button > button:hover {
        background-color: #c0392b;
    }
    /* Title */
    h1 {
        color: #2c3e50;
        font-family: 'Arial', sans-serif;
        text-align: center;
        font-size: 28px;
    }
    /* Fact output */
    .facts-box {
        background-color: white;
        padding: 12px;
        border-radius: 8px;
        box-shadow: 0 2px 6px rgba(0,0,0,0.1);
        margin-top: 15px;
        font-size: 14px;
    }
    /* Footer */
    .footer {
        text-align: center;
        color: #7f8c8d;
        font-size: 12px;
        margin-top: 20px;
    }
    /* Sidebar */
    .sidebar .sidebar-content {
        background-color: #ffffff;
        padding: 10px;
        border-radius: 8px;
    }
    </style>
""", unsafe_allow_html=True)

# Initialize session state for search history
if 'history' not in st.session_state:
    st.session_state.history = []

# Header
st.title("🌟 Celebrity Facts Bot")

# Instructions
st.markdown("Enter a celebrity's name (e.g., 'Tom Hanks') or click 'Random Celebrity' to explore facts from Wikipedia.")

# Input validation
def is_valid_name(name):
    if not name:
        return False
    if len(name.strip()) < 2:
        return False
    if any(char.isdigit() for char in name):
        return False
    return True

# Create layout
with st.container():
    col1, col2 = st.columns([3, 1])
    
    with col1:
        celebrity_name = st.text_input("Celebrity Name", placeholder="e.g., Elon Musk", key="celebrity_input")
        if celebrity_name and not is_valid_name(celebrity_name):
            st.warning("Please enter a valid name (no numbers, at least 2 characters).")
    
    with col2:
        st.markdown("")  # Spacer
        get_facts = st.button("Get Facts", key="get_facts")
        random_celeb = st.button("Random Celebrity", key="random_celeb")
        clear_input = st.button("Clear", key="clear_input", help="Clear the input field", type="secondary")

# Handle clear input
if clear_input:
    st.session_state.celebrity_input = ""  # Reset input field
    st.rerun()

# List of celebrities for random selection
random_celebrities = ["Tom Hanks", "Beyoncé", "Elon Musk", "Oprah Winfrey", "Leonardo DiCaprio"]

# Handle button clicks
if get_facts or random_celeb:
    selected_name = celebrity_name if get_facts else random.choice(random_celebrities) if random_celeb else ""
    
    if selected_name:
        if is_valid_name(selected_name):
            with st.spinner("Fetching facts..."):
                facts = fetch_celebrity_facts(selected_name)
            
            # Display results
            if "Error" in facts or "Sorry" in facts or "Please provide" in facts:
                st.error(facts)
            else:
                st.success(f"**Facts about {selected_name}:**")
                st.markdown(f"<div class='facts-box'>{facts}</div>", unsafe_allow_html=True)
                # Add to history if not an error
                if selected_name not in st.session_state.history:
                    st.session_state.history.append(selected_name)
                    if len(st.session_state.history) > 5:  # Limit history to 5
                        st.session_state.history.pop(0)
        else:
            st.error("Please enter a valid celebrity name (no numbers, at least 2 characters).")
    else:
        st.error("Please enter a celebrity name.")

# Sidebar for search history
with st.sidebar:
    st.header("Recent Searches")
    if st.session_state.history:
        for name in st.session_state.history:
            if st.sidebar.button(name, key=f"history_{name}"):
                st.session_state.celebrity_input = name
                st.rerun()
    else:
        st.write("No recent searches.")
