"""
Chat interface tab with streaming and status updates
"""
import streamlit as st
from src.rag import get_rag_engine
from src.embedder import get_embedder
from src.ingest import process_document
import os
import json
from typing import List, Dict


def render_chat_tab():
    st.header("📘 Chat Interface")
    
    # Check if a notebook is selected
    if not st.session_state.get('current_notebook'):
        st.warning("Please select or create a notebook first in the sidebar.")
        return
    
    # Multi-hop reasoning toggle
    multi_hop = st.toggle("Multi-hop reasoning", 
                         value=False, 
                         help="Enable for complex queries that require multiple steps to answer")
    
    # Context size slider (1-10 chunks)
    context_size = st.slider("Context size", 
                            min_value=1, 
                            max_value=10, 
                            value=5, 
                            help="Number of document chunks to include in context")
    
    # Dynamic context sizing toggle
    dynamic_context = st.toggle("Dynamic context sizing", 
                               value=True, 
                               help="Automatically adjust context size based on query complexity")
    
    # Speed prioritization option
    speed_priority = st.toggle("Speed prioritization", 
                              value=False, 
                              help="Reduce context size for faster responses")
    
    # Chat input
    user_input = st.chat_input("Ask a question about your documents...")
    
    if user_input:
        # Display user message
        with st.chat_message("user"):
            st.write(user_input)
        
        # Display assistant response with status updates
        with st.chat_message("assistant"):
            message_placeholder = st.empty()
            
            # Show status while processing
            with st.spinner("🔍 Retrieving relevant documents..."):
                # Get the notebook path
                notebook_path = f"notebooks/{st.session_state.current_notebook}"
                
                # Load document chunks
                chunks_path = os.path.join(notebook_path, "chunks.json")
                if os.path.exists(chunks_path):
                    with open(chunks_path, "r") as f:
                        chunks = json.load(f)
                else:
                    chunks = []
                
                if not chunks:
                    st.write("No documents have been added to this notebook yet.")
                    return
                
                # Get embedder instance
                embedder = get_embedder()
                
                # Create embedding for the query
                query_embedding = embedder.embed_text(user_input)
                
                # Get embeddings for all chunks
                chunk_texts = [chunk["text"] for chunk in chunks]
                chunk_embeddings = embedder.embed_texts(chunk_texts)
                
                # Find most similar chunks
                similar_indices = embedder.find_most_similar(
                    query_embedding, 
                    chunk_embeddings, 
                    top_k=context_size
                )
                
                # Get the relevant context
                context_parts = []
                for idx in similar_indices:
                    context_parts.append(chunks[idx]["text"])
                
                context = "\n\n".join(context_parts)
            
            with st.spinner("🧠 Generating response..."):
                # Get RAG engine instance
                rag_engine = get_rag_engine()
                
                # Get response with confidence
                result = rag_engine.ask_with_confidence(user_input, context)
                answer = result["answer"]
                confidence = result["confidence"]
                
                # Display confidence indicator
                if confidence == "high":
                    st.markdown("🟢 **High Confidence**")
                elif confidence == "medium":
                    st.markdown("🟡 **Medium Confidence**")
                else:
                    st.markdown("🔴 **Low Confidence**")
                
                # Display the answer
                st.write(answer)
                
                # Display source context if requested
                if st.expander("📄 Show source context"):
                    for i, idx in enumerate(similar_indices):
                        with st.container():
                            st.markdown(f"**Source {i+1}:**")
                            st.caption(chunks[idx]["text"][:200] + "..." if len(chunks[idx]["text"]) > 200 else chunks[idx]["text"])