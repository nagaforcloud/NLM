"""
Embedding generation module
Creates embeddings for text chunks using local models
"""
from sentence_transformers import SentenceTransformer
import numpy as np
from typing import List
from config import EMBEDDING_MODEL_NAME, EMBEDDING_SIZE


class Embedder:
    def __init__(self):
        try:
            # Try to load the embedding model, with fallback options
            self.model = SentenceTransformer(EMBEDDING_MODEL_NAME, trust_remote_code=True)
        except Exception as e:
            print(f"Error loading embedding model {EMBEDDING_MODEL_NAME}: {e}")
            print(f"No sentence-transformers model found with name {EMBEDDING_MODEL_NAME}. Creating a new one with mean pooling.")
            try:
                # Try loading with local files or using a fallback
                from transformers import AutoTokenizer, AutoModel
                import torch
                # Fallback to a simpler model if the default fails
                self.model = SentenceTransformer('all-MiniLM-L6-v2')
                print("Successfully loaded fallback embedding model: all-MiniLM-L6-v2")
            except Exception as fallback_error:
                print(f"Error with fallback model: {fallback_error}")
                print("Creating a dummy embedder that returns zero vectors.")
                self.model = None
        self.embedding_size = EMBEDDING_SIZE
    
    def embed_text(self, text: str) -> List[float]:
        """Generate embedding for a single text"""
        if self.model is None:
            # Return a dummy embedding if model is not loaded
            return [0.0] * self.embedding_size
        embedding = self.model.encode([text])
        return embedding[0].tolist()
    
    def embed_texts(self, texts: List[str]) -> List[List[float]]:
        """Generate embeddings for multiple texts"""
        if self.model is None:
            # Return dummy embeddings if model is not loaded
            return [[0.0] * self.embedding_size for _ in texts]
        embeddings = self.model.encode(texts)
        return [emb.tolist() for emb in embeddings]
    
    def cosine_similarity(self, emb1: List[float], emb2: List[float]) -> float:
        """Calculate cosine similarity between two embeddings"""
        emb1 = np.array(emb1)
        emb2 = np.array(emb2)
        
        # Normalize the vectors
        emb1 = emb1 / np.linalg.norm(emb1)
        emb2 = emb2 / np.linalg.norm(emb2)
        
        # Calculate cosine similarity
        similarity = np.dot(emb1, emb2)
        return float(similarity)
    
    def find_most_similar(self, query_embedding: List[float], 
                         embeddings: List[List[float]], 
                         top_k: int = 5) -> List[int]:
        """Find the indices of the most similar embeddings"""
        if self.model is None and not embeddings:
            return []
        
        similarities = []
        for i, emb in enumerate(embeddings):
            sim = self.cosine_similarity(query_embedding, emb)
            similarities.append((i, sim))
        
        # Sort by similarity in descending order and return top_k indices
        similarities.sort(key=lambda x: x[1], reverse=True)
        return [idx for idx, _ in similarities[:top_k]]


# Global instance
try:
    embedder = Embedder()
except Exception as e:
    print(f"Failed to create embedder instance: {e}")
    embedder = None


def get_embedder():
    global embedder
    if embedder is None:
        try:
            embedder = Embedder()
        except Exception as e:
            print(f"Failed to create embedder: {e}")
            return None
    return embedder