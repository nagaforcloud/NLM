import streamlit as st
import os
import asyncio
from config import *

# Import UI components
from ui.chat_tab import render_chat_tab
from ui.documents_tab import render_documents_tab
from src.notebook_manager import get_notebook_manager


def main():
    st.set_page_config(
        page_title=APP_TITLE,
        page_icon="📘",
        layout="wide",
        initial_sidebar_state="expanded"
    )
    
    st.title(APP_TITLE)
    st.write(f"Version: {VERSION}")
    
    # Initialize session state
    if 'current_notebook' not in st.session_state:
        st.session_state.current_notebook = None
    
    # Sidebar navigation
    with st.sidebar:
        st.header("Navigation")
        tab = st.radio("Select a tab:", ["Chat", "Documents", "Privacy", "You Model", "Graph View", "Templates"])
        
        # Notebook management
        st.header("Notebook Management")
        notebook_manager = get_notebook_manager()
        notebooks = notebook_manager.list_notebooks()
        
        if notebooks:
            notebook_options = {nb["name"]: nb["id"] for nb in notebooks}
            selected_notebook_name = st.selectbox(
                "Select Notebook", 
                options=[""] + list(notebook_options.keys())
            )
            if selected_notebook_name:
                st.session_state.current_notebook = notebook_options[selected_notebook_name]
                st.success(f"Using notebook: {selected_notebook_name}")
        
        notebook_name = st.text_input("Create New Notebook")
        if st.button("Create Notebook"):
            if notebook_name:
                notebook_id = notebook_manager.create_notebook(notebook_name)
                st.session_state.current_notebook = notebook_id
                st.success(f"Notebook '{notebook_name}' created!")
        
        # Show current notebook status
        if st.session_state.current_notebook:
            current_nb = notebook_manager.get_notebook(st.session_state.current_notebook)
            if current_nb:
                st.info(f"Active: {current_nb['name']}")
    
    # Main content based on selected tab
    if tab == "Chat":
        render_chat_tab()
    elif tab == "Documents":
        render_documents_tab()
    elif tab == "Privacy":
        st.header("Privacy Controls")
        st.write("Privacy settings and controls will be implemented here")
        st.write("All processing happens locally - no data leaves your device.")
    elif tab == "You Model":
        st.header("Personalization Settings")
        st.write("User persona and personalization settings will be implemented here")
    elif tab == "Graph View":
        st.header("Knowledge Graph Visualization")
        st.write("Knowledge graph visualization will be implemented here")
    elif tab == "Templates":
        st.header("Template Management")
        st.write("Prompt template management will be implemented here")


if __name__ == "__main__":
    # Fix for asyncio event loop issue on some systems
    try:
        if not asyncio.get_event_loop().is_running():
            import nest_asyncio
            nest_asyncio.apply()
    except RuntimeError:
        # If there's still an issue, create a new event loop
        asyncio.set_event_loop(asyncio.new_event_loop())
    main()