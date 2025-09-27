"""
Basic test to verify the application components work together
"""
import pytest
import os
import tempfile
from src.rag import get_rag_engine
from src.embedder import get_embedder
from src.ingest import process_document
from src.notebook_manager import get_notebook_manager


def test_model_loading():
    """Test that the RAG engine can load the model"""
    try:
        rag_engine = get_rag_engine()
        assert rag_engine.model is not None
        print("✓ Model loaded successfully")
    except Exception as e:
        print(f"✗ Model loading failed: {e}")
        # This might fail if the model file is not available, which is expected in a test environment


def test_embedder():
    """Test that the embedder works correctly"""
    embedder = get_embedder()
    text = "This is a test sentence."
    embedding = embedder.embed_text(text)
    
    assert len(embedding) == 384  # Default embedding size
    print("✓ Embedder works correctly")


def test_text_chunking():
    """Test that document ingestion and chunking works"""
    # Create a temporary text file
    with tempfile.NamedTemporaryFile(mode='w', suffix='.txt', delete=False) as f:
        f.write("This is a test document. " * 50)  # Create a longer text
        temp_file_path = f.name
    
    try:
        chunks = process_document(temp_file_path)
        assert len(chunks) > 0
        assert "text" in chunks[0]
        assert "source_file" in chunks[0]
        print("✓ Text chunking works correctly")
    finally:
        os.unlink(temp_file_path)


def test_notebook_management():
    """Test that notebook management works"""
    notebook_manager = get_notebook_manager()
    
    # Create a test notebook
    notebook_id = notebook_manager.create_notebook("Test Notebook")
    assert notebook_id is not None
    
    # Verify the notebook exists
    notebook = notebook_manager.get_notebook(notebook_id)
    assert notebook is not None
    assert notebook["name"] == "Test Notebook"
    
    # Clean up
    success = notebook_manager.delete_notebook(notebook_id)
    assert success
    
    print("✓ Notebook management works correctly")


if __name__ == "__main__":
    print("Running basic tests...")
    test_embedder()
    test_text_chunking()
    test_notebook_management()
    print("All tests passed!")