import streamlit as st
from supabase import create_client, Client
from dotenv import load_dotenv
import os
import time

# Load environment variables
load_dotenv()

# Initialize Supabase client
url = os.getenv("SUPABASE_URL")
key = os.getenv("SUPABASE_KEY")
supabase: Client = create_client(url, key)

# Function to fetch all conversations from Supabase, sorted by created_at in descending order
def get_conversation():
    try:
        response = supabase.table('conversationmemories').select('*').order('id', desc=True).execute()
        return response.data
    except Exception as e:
        st.error(f"Error fetching conversations: {str(e)}")
        return []

# Streamlit app
st.title("Conversation Memories")
st.write("This page displays the conversation memories stored in the database, newest first.")

# Initialize session state for conversations
if 'conversations' not in st.session_state:
    st.session_state['conversations'] = get_conversation()
    st.session_state['last_updated'] = time.time()

# Refresh button
if st.button("Refresh Conversations"):
    st.session_state['conversations'] = get_conversation()
    st.session_state['last_updated'] = time.time()

# Display conversations
if st.session_state['conversations']:
    for conversation in st.session_state['conversations']:
        st.write(f"ID: {conversation['id']}")
        st.write(f"Created At: {conversation['created_at']}")
        st.write(f"User Message: {conversation['user_message']}")
        st.write(f"Assistant Message: {conversation['assistant_message']}")
        st.write(f"Recipient: {conversation['recipient']}")
        st.write(f"Sender: {conversation['sender']}")
        st.write(f"Name: {conversation['name']}")
        st.write("---")  # Separator between conversations
else:
    st.write("No conversation memories found.")

# Display last updated time
st.write(f"Last updated: {time.strftime('%Y-%m-%d %H:%M:%S', time.localtime(st.session_state['last_updated']))}")