"""
Document ingestion module
Handles PDF, DOCX, and TXT file parsing and chunking
"""
import os
import fitz  # PyMuPDF
from docx import Document
import tempfile
from typing import List, Dict
from config import CHUNK_SIZE, CHUNK_OVERLAP


def read_pdf(file_path: str) -> str:
    """Read text content from PDF file"""
    doc = fitz.open(file_path)
    text = ""
    for page in doc:
        text += page.get_text()
    doc.close()
    return text


def read_docx(file_path: str) -> str:
    """Read text content from DOCX file"""
    doc = Document(file_path)
    paragraphs = [p.text for p in doc.paragraphs if p.text]
    return "\n".join(paragraphs)


def read_txt(file_path: str) -> str:
    """Read text content from TXT file"""
    with open(file_path, 'r', encoding='utf-8') as f:
        return f.read()


def chunk_text(text: str) -> List[Dict[str, str]]:
    """Split text into overlapping chunks"""
    # Simple word-based tokenization for chunking
    words = text.split()
    chunks = []
    
    # Calculate chunk size and overlap in words
    chunk_word_size = CHUNK_SIZE
    overlap_size = CHUNK_OVERLAP
    
    start_idx = 0
    while start_idx < len(words):
        end_idx = min(start_idx + chunk_word_size, len(words))
        chunk_text = " ".join(words[start_idx:end_idx])
        
        chunks.append({
            "text": chunk_text,
            "start_idx": start_idx,
            "end_idx": end_idx
        })
        
        # Move to next chunk with overlap
        start_idx += (chunk_word_size - overlap_size)
        if start_idx >= end_idx:  # Prevent infinite loop
            start_idx = end_idx
    
    return chunks


def process_document(file_path: str) -> List[Dict[str, str]]:
    """Process a document based on its file extension"""
    file_ext = os.path.splitext(file_path)[1].lower()
    
    if file_ext == '.pdf':
        text = read_pdf(file_path)
    elif file_ext == '.docx':
        text = read_docx(file_path)
    elif file_ext == '.txt':
        text = read_txt(file_path)
    else:
        raise ValueError(f"Unsupported file format: {file_ext}")
    
    # Chunk the text content
    chunks = chunk_text(text)
    
    # Add metadata to each chunk
    processed_chunks = []
    for i, chunk in enumerate(chunks):
        processed_chunks.append({
            "id": f"chunk_{i}",
            "text": chunk["text"],
            "source_file": os.path.basename(file_path),
            "start_idx": chunk["start_idx"],
            "end_idx": chunk["end_idx"]
        })
    
    return processed_chunks


def save_chunks(chunks: List[Dict[str, str]], notebook_path: str):
    """Save processed chunks to the notebook directory"""
    import json
    with open(f"{notebook_path}/chunks.json", "w") as f:
        json.dump(chunks, f, indent=2)


def process_and_save(file_path: str, notebook_path: str) -> List[Dict[str, str]]:
    """Process a document and save chunks to the notebook"""
    chunks = process_document(file_path)
    save_chunks(chunks, notebook_path)
    return chunks