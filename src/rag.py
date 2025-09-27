"""
RAG (Retrieval Augmented Generation) Engine
Implements local LLM integration with Qwen-3 for question answering
"""
import os
from config import MODEL_PATH, MODEL_N_CTX, MODEL_N_THREADS, MODEL_N_GPU_LAYERS, MODEL_ROPE_SCALING
from llama_cpp import Llama
import numpy as np
from typing import List, Dict, Optional, Generator
import time


class RAGEngine:
    def __init__(self):
        self.model = None
        self._load_model()
    
    def _load_model(self):
        """Load the Qwen-3 model using llama.cpp"""
        if not os.path.exists(MODEL_PATH):
            print(f"Model file not found at {MODEL_PATH}")
            print("Please download the Qwen3-4B-Instruct-2507-Q4_K_M.gguf model file to the models/ directory")
            return
        
        try:
            self.model = Llama(
                model_path=MODEL_PATH,
                n_ctx=MODEL_N_CTX,
                n_threads=MODEL_N_THREADS,
                n_gpu_layers=MODEL_N_GPU_LAYERS,
                rope_scaling=MODEL_ROPE_SCALING,
                verbose=False
            )
            print("Model loaded successfully")
        except Exception as e:
            print(f"Error loading model: {e}")
            # Don't raise the exception, just print a warning
            print("RAG engine initialized without model. Functionality will be limited.")
    
    def _calculate_max_context_length(self, question: str, full_context: str) -> int:
        """Calculate the maximum length for context to fit within the model's context window"""
        # Reserve tokens for system prompt, question, answer, and separators
        # Estimating tokens: roughly 4 chars per token on average for English text
        system_prompt = """<|system|>
You are a helpful AI assistant that answers questions based on provided context. Always base your answers on the context provided.</s>
<|user|>
Context: """
        question_prompt = f"""

Question: {question}

Answer:</s>
<|assistant|>
"""
        
        # Estimate token count (rough estimate: divide character count by 4)
        system_tokens = len(system_prompt) // 4
        question_tokens = len(question_prompt) // 4
        reserved_tokens = system_tokens + question_tokens + 512  # +512 for answer tokens
        
        # Calculate max context tokens (subtracting a safety margin)
        max_context_tokens = MODEL_N_CTX - reserved_tokens - 256  # Safety margin
        
        # Convert back to character length (roughly 4 chars per token)
        max_context_length = max(max_context_tokens * 4, 1000)  # Minimum of 1000 characters
        
        return max_context_length
    
    def ask(self, question: str, context: str = "") -> str:
        """Basic question answering with context"""
        if not self.model:
            # Return a dummy response when model is not available
            return f"Model not available. Question: {question}. Context: {context}"
        
        # Truncate context if it's too long to fit within the model's context window
        # Reserve tokens for the system prompt, question, and answer generation
        max_context_length = self._calculate_max_context_length(question, context)
        if len(context) > max_context_length:
            context = context[:max_context_length]
            # Try to cut at a sentence boundary if possible
            last_sentence = context.rfind('.')
            if last_sentence > max_context_length * 0.8:  # Only if it's reasonably close
                context = context[:last_sentence + 1]
        
        # Create a prompt for the Qwen-3 model using its specific format
        prompt = f"""<|system|>
You are a helpful AI assistant that answers questions based on provided context. Always base your answers on the context provided.</s>
<|user|>
Context: {context}

Question: {question}

Answer:</s>
<|assistant|>
"""
        
        response = self.model(
            prompt,
            max_tokens=512,
            temperature=0.7,
            top_p=0.9,
            repeat_penalty=1.1,
            stop=["</s>"]
        )
        
        return response['choices'][0]['text'].strip()
    
    def ask_stream(self, question: str, context: str = "") -> Generator[str, None, None]:
        """Stream the response token by token"""
        if not self.model:
            # When model is not available, return a simple message
            yield "Model not available for streaming."
            return
        
        # Truncate context if it's too long to fit within the model's context window
        max_context_length = self._calculate_max_context_length(question, context)
        if len(context) > max_context_length:
            context = context[:max_context_length]
            # Try to cut at a sentence boundary if possible
            last_sentence = context.rfind('.')
            if last_sentence > max_context_length * 0.8:  # Only if it's reasonably close
                context = context[:last_sentence + 1]
        
        prompt = f"""<|system|>
You are a helpful AI assistant that answers questions based on provided context.</s>
<|user|>
Context: {context}

Question: {question}

Answer:</s>
<|assistant|>
"""
        
        for token in self.model(
            prompt,
            max_tokens=512,
            temperature=0.7,
            top_p=0.9,
            repeat_penalty=1.1,
            stop=["</s>"],
            stream=True
        ):
            text = token['choices'][0]['text']
            if text:
                yield text
    
    def ask_with_confidence(self, question: str, context: str = "") -> Dict:
        """Answer with confidence scoring"""
        answer = self.ask(question, context)
        
        # Simple confidence assessment based on answer length and context relevance
        if "Model not available" in answer:
            confidence = "low"
        else:
            confidence = "high"  # Default to high for now
            
            if len(answer) < 10:
                confidence = "low"
            elif len(context) == 0:
                confidence = "medium"
            elif "i don't know" in answer.lower() or "i don't have" in answer.lower():
                confidence = "low"
        
        return {
            "answer": answer,
            "confidence": confidence,
            "context_used": len(context) > 0
        }


# Global instance
try:
    rag_engine = RAGEngine()
except Exception as e:
    print(f"Failed to create RAG engine instance: {e}")
    rag_engine = None


def get_rag_engine():
    global rag_engine
    if rag_engine is None:
        try:
            rag_engine = RAGEngine()
        except Exception as e:
            print(f"Failed to create RAG engine: {e}")
            return None
    return rag_engine