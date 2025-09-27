# NotebookLM-Local: Running the Application

This document provides detailed instructions on how to set up and run the NotebookLM-Local application.

## Prerequisites

Before running the application, ensure you have:

- **Python 3.9 or higher**
- **macOS with Apple Silicon (M1/M2/M3)** recommended for optimal performance
- **16GB+ RAM** recommended
- **Access to the internet** (for downloading required models and dependencies)
- **Git** installed (for cloning the repository)

## Setup Instructions

### 1. Clone the Repository

```bash
git clone https://github.com/yourusername/NotebookLM-Local.git
cd NotebookLM-Local
```

### 2. Create Virtual Environment

```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

### 3. Install Python Dependencies

```bash
pip install -r requirements.txt
```

### 4. Download Required Models

The application requires two models to function properly:

#### Download the Qwen-3 Model
1. Download `Qwen3-4B-Instruct-2507-Q4_K_M.gguf` from [Hugging Face](https://huggingface.co/Qwen/Qwen3-4B-Instruct) or other sources
2. Place the file in the `models/` directory
3. Ensure the file name matches exactly: `models/Qwen3-4B-Instruct-2507-Q4_K_M.gguf`

#### Embedding Model
The BGE micro embedding model (`BAAI/bge-micro-v2`) will be downloaded automatically when first needed, or you can manually download it:

```bash
# This will be downloaded automatically by the application when first used
```

### 5. Verify Setup

Make sure all required directories exist:

```bash
mkdir -p models notebooks uploads summaries logs
```

## Running the Application

### Basic Run

After setting up the environment and downloading the required models:

```bash
source venv/bin/activate
streamlit run main.py
```

The application will start and be accessible at [http://localhost:8501](http://localhost:8501)

### Demo Mode

To run the application with a sample notebook:

```bash
streamlit run main.py demo=true
```

> Note: Actual demo mode functionality needs to be implemented in the main.py file to handle the `demo=true` argument.

### Running with Custom Configuration

To run the application with a specific port:

```bash
streamlit run main.py --server.port=8080
```

## Using the Application

### 1. Starting the Application
After running the `streamlit run main.py` command, your default browser should automatically open the application. If not, navigate to [http://localhost:8501](http://localhost:8501) in your browser.

### 2. Creating a Notebook
1. In the sidebar, enter a name in the "Create New Notebook" field
2. Click "Create Notebook" button
3. The notebook will be created and become active

### 3. Uploading Documents
1. Navigate to the "Documents" tab
2. Click the "Browse files" button
3. Select PDF, DOCX, or TXT files to upload
4. The documents will be processed and chunks will be stored for retrieval

### 4. Asking Questions
1. Navigate to the "Chat" tab
2. In the chat interface, you can adjust settings:
   - Toggle multi-hop reasoning for complex queries
   - Adjust context size (1-10 chunks)
   - Enable dynamic context sizing
   - Toggle speed prioritization
3. Type your question in the input box and submit
4. View the response with confidence indicators and source context

### 5. Other Features
- **Privacy Controls**: Access privacy settings in the dedicated tab
- **Template Management**: Manage custom prompt templates
- **Knowledge Graph View**: Visualize connections in your documents (feature to be implemented)

## Troubleshooting

### Common Issues

#### Model Not Loading
- **Issue**: Application shows error about not finding the model file
- **Solution**: Ensure `Qwen3-4B-Instruct-2507-Q4_K_M.gguf` is in the `models/` directory with exact name

#### Memory Issues
- **Issue**: Application crashes or runs slowly
- **Solution**: Reduce `MODEL_N_CTX` in `config.py` or close other applications to free up RAM

#### Embedding Model Not Found
- **Issue**: Error about BAAI/bge-micro-v2 model
- **Solution**: The model should download automatically, but ensure internet access and check Hugging Face access

#### Port Already in Use
- **Issue**: Error about port 8501 being in use
- **Solution**: Run with a different port: `streamlit run main.py --server.port=8502`

### Verbose Logging
To enable detailed logging for debugging:

```bash
export DEBUG=1
streamlit run main.py
```

### Performance Monitoring
- Monitor memory usage in the sidebar
- Check response times in the app interface
- Adjust context size based on query complexity

## Configuration

### Configuration File
The application configuration is in `config.py`:

- `MODEL_PATH`: Path to the Qwen-3 model file
- `MODEL_N_CTX`: Context length (default: 8192)
- `MODEL_N_THREADS`: Number of CPU threads to use (default: 4)
- `MODEL_N_GPU_LAYERS`: Number of layers to offload to GPU (default: 1)
- `EMBEDDING_MODEL_NAME`: Name of the embedding model
- `CHUNK_SIZE`: Size of text chunks (default: 512)
- `CHUNK_OVERLAP`: Overlap between chunks (default: 64)
- `APP_TITLE`: Title of the application
- `VERSION`: Application version

### Recommended Settings
- For better performance on Apple Silicon Macs: Set `MODEL_N_GPU_LAYERS = 1` to use Metal acceleration
- For systems with limited RAM: Reduce `MODEL_N_CTX` to 4096 or 2048

## Development

### Running in Development Mode
For development, it's recommended to run with auto-reload:

```bash
streamlit run main.py --server.runOnSave=true
```

### Adding New Features
- UI components are in the `ui/` directory
- Core functionality is in the `src/` directory
- Tests are in the `tests/` directory

## Stopping the Application

To stop the running application, use `Ctrl+C` in the terminal where it's running.

## Notes

- All processing happens locally - no data leaves your device
- The first run after downloading the models may take longer as the models are loaded into memory
- Large documents will take more time to process and store
- For optimal performance, use a machine with Apple Silicon and 16GB+ of RAM

## Getting Help

If you encounter issues:
1. Check the troubleshooting section above
2. Look at the logs in the `logs/` directory (if implemented)
3. Create an issue in the GitHub repository
4. Ensure your system meets the prerequisites