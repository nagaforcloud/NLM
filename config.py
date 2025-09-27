# Model settings for Qwen-3
MODEL_PATH = "models/Qwen3-4B-Instruct-2507-Q4_K_M.gguf"
MODEL_N_CTX = 8192              # Can go up to 32k, but 8k is safer for RAM
MODEL_N_THREADS = 4
MODEL_N_GPU_LAYERS = 1          # Offload to GPU via Metal
MODEL_ROPE_SCALING = True       # Required for longer contexts

# Embedding model
EMBEDDING_MODEL_NAME = "BAAI/bge-small-en-v1.5"  # Valid BGE model
EMBEDDING_SIZE = 384

# Chunking
CHUNK_SIZE = 512                # Qwen handles longer context better
CHUNK_OVERLAP = 64

# Plugins
ENABLE_PLUGINS = True          # Set to True to enable plugin system

# App
APP_TITLE = "Local RAG & Notebook Application"

# Version
VERSION = "1.0.0"