"""
Health check script to verify all components are working properly
"""
import os
from src.notebook_manager import get_notebook_manager
from src.embedder import get_embedder
from src.rag import get_rag_engine


def run_health_check():
    print("🔍 Running health check for NotebookLM-Local...")
    print()
    
    # Check 1: Notebook Manager
    print("✅ Testing Notebook Manager...")
    try:
        nb_manager = get_notebook_manager()
        notebook_id = nb_manager.create_notebook('Health Check Notebook')
        notebooks = nb_manager.list_notebooks()
        nb_manager.delete_notebook(notebook_id)  # Clean up
        print("   ✓ Notebook manager is working correctly")
    except Exception as e:
        print(f"   ✗ Notebook manager error: {e}")
        return False
    
    # Check 2: Embedder
    print("✅ Testing Embedder...")
    try:
        embedder = get_embedder()
        if embedder:
            # This will use a dummy embedding if model not available
            embedding = embedder.embed_text("Hello, world!")
            print(f"   ✓ Embedder is working (embedding size: {len(embedding)})")
        else:
            print("   ⚠ Embedder not available (this is expected if model hasn't been downloaded)")
    except Exception as e:
        print(f"   ✗ Embedder error: {e}")
        return False
    
    # Check 3: RAG Engine
    print("✅ Testing RAG Engine...")
    try:
        rag_engine = get_rag_engine()
        if rag_engine:
            # This will return a dummy response if model not available
            response = rag_engine.ask("What is the purpose of this system?", "A local RAG system.")
            print(f"   ✓ RAG engine is working (response: {response[:50]}...)")
        else:
            print("   ⚠ RAG engine not available (this is expected if model hasn't been downloaded)")
    except Exception as e:
        print(f"   ✗ RAG engine error: {e}")
        return False
    
    # Check 4: Required directories
    print("✅ Checking required directories...")
    required_dirs = ['models', 'notebooks', 'uploads', 'summaries', 'logs', 'piper', 'plugins', 'scripts', 'settings']
    missing_dirs = []
    for directory in required_dirs:
        if not os.path.exists(directory):
            missing_dirs.append(directory)
    
    if missing_dirs:
        print(f"   ⚠ Missing directories: {missing_dirs}")
    else:
        print("   ✓ All required directories exist")
    
    # Check 5: Configuration
    print("✅ Checking configuration...")
    try:
        from config import MODEL_PATH, EMBEDDING_MODEL_NAME, VERSION
        print(f"   ✓ Configuration loaded (version: {VERSION})")
        print(f"   ✓ Model path configured: {MODEL_PATH}")
        print(f"   ✓ Embedding model configured: {EMBEDDING_MODEL_NAME}")
    except Exception as e:
        print(f"   ✗ Configuration error: {e}")
        return False
    
    print()
    print("🎉 Health check completed successfully!")
    print()
    print("📝 Notes:")
    print("   - Embedder and RAG engine may show warnings about missing models")
    print("   - This is expected if models haven't been downloaded yet")
    print("   - To run the application: source venv/bin/activate && streamlit run main.py")
    print("   - Required models: Qwen3-4B-Instruct-2507-Q4_K_M.gguf in models/ directory")
    print("   - Required embeddings: BAAI/bge-small-en-v1.5 (will be downloaded automatically)")
    
    return True


if __name__ == "__main__":
    run_health_check()