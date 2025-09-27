"""
Document management tab
"""
import streamlit as st
from src.ingest import process_and_save
from src.notebook_manager import get_notebook_manager
import os


def render_documents_tab():
    st.header("📁 Document Management")
    
    # Check if a notebook is selected
    if not st.session_state.get('current_notebook'):
        st.warning("Please select or create a notebook first in the sidebar.")
        return
    
    st.subheader("Upload Documents")
    
    # File uploader for PDF, DOCX, TXT
    uploaded_files = st.file_uploader(
        "Choose documents to upload", 
        type=['pdf', 'docx', 'txt'],
        accept_multiple_files=True
    )
    
    if uploaded_files:
        notebook_manager = get_notebook_manager()
        notebook_path = f"notebooks/{st.session_state.current_notebook}"
        
        for uploaded_file in uploaded_files:
            # Create uploads directory if it doesn't exist
            os.makedirs("uploads", exist_ok=True)
            
            # Save uploaded file temporarily
            temp_path = os.path.join("uploads", uploaded_file.name)
            with open(temp_path, "wb") as f:
                f.write(uploaded_file.getbuffer())
            
            # Process the document
            with st.spinner(f"Processing {uploaded_file.name}..."):
                try:
                    chunks = process_and_save(temp_path, notebook_path)
                    notebook_manager.add_source(
                        st.session_state.current_notebook, 
                        temp_path, 
                        os.path.splitext(uploaded_file.name)[1][1:]  # Get file extension without dot
                    )
                    
                    st.success(f"Successfully processed {uploaded_file.name}! Created {len(chunks)} chunks.")
                except Exception as e:
                    st.error(f"Error processing {uploaded_file.name}: {str(e)}")
    
    st.subheader("Current Notebook Documents")
    
    # Display list of documents in current notebook
    notebook_path = f"notebooks/{st.session_state.current_notebook}"
    chunks_path = os.path.join(notebook_path, "chunks.json")
    
    if os.path.exists(chunks_path):
        import json
        with open(chunks_path, "r") as f:
            chunks = json.load(f)
        
        if chunks:
            st.write(f"Total chunks in notebook: {len(chunks)}")
            
            # Display first few chunks as example
            st.write("Sample chunks:")
            for i, chunk in enumerate(chunks[:3]):  # Show first 3 chunks
                with st.expander(f"Chunk {i+1} ({chunk['source_file']})"):
                    st.caption(chunk["text"][:200] + "..." if len(chunk["text"]) > 200 else chunk["text"])
        else:
            st.info("No documents have been added to this notebook yet.")
    else:
        st.info("No documents have been added to this notebook yet.")