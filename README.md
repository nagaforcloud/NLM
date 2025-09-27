# NotebookLM-Local

A privacy-first, offline alternative to Google's NotebookLM, running entirely on local hardware with no cloud dependencies. Users can upload documents (PDF, TXT, DOCX), automatically generate summaries, ask questions about content with answers grounded in sources (RAG), organize knowledge into \"notebooks\", and optionally listen to audio summaries.

All processing happens **locally** — no data leaves the device.

## Features

- Document upload (PDF, DOCX, TXT)
- Local RAG (Retrieval Augmented Generation) with Qwen-3 4B model
- Knowledge organization in notebooks
- Privacy-first design (all processing local)
- Streaming responses
- Confidence indicators
- Multi-hop reasoning
- Notebooks import/export (.nblb format)

## Prerequisites

- Python 3.9 or higher
- 16GB+ RAM recommended
- macOS with Apple Silicon (M1/M2/M3) recommended for Metal acceleration

## Setup

1. Create virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\\Scripts\\activate
   ```

2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

3. Download required models:
   - Qwen3-4B-Instruct-2507-Q4_K_M.gguf -> models/

4. Run the application:
   ```bash
   streamlit run main.py
   ```

## Demo Mode

To run with a sample notebook:
```bash
streamlit run main.py demo=true
```# NLM
