# PDF Console Assistant (Local LLM)

A simple console based PDF assistant built with Python and Ollama.

This tool allows you to:

- Load any PDF file
- Generate an automatic document overview
- Ask questions about the document
- Get answers based only on the PDF content

All processing runs locally using a free Ollama model, no API keys required.

## Features

- Interactive PDF path input
- Automatic document summary
- Question answer loop
- Local only processing (no external API)
- Uses gemma3:4b via Ollama

## Requirements

### 1. Install Python package

```
pip install pypdf
```

### 2. Install Ollama

Download and install from:

https://ollama.com/download

Verify installation:

```
ollama --version
```

### 3. Pull the model

```
ollama pull gemma3:4b
```

### 4. How to Run

```
python main.py
```

You will see:

```
===== PDF Assistant =====
Enter PDF file path:
```

- Enter the full path to your PDF file
- The assistant generates a document overview
- Ask questions about the document
- Type exit to quit

## Project Structure

```
pdf-assistant/
│
├── main.py
├── README.md
└── requirements.txt
```

requirements.txt:

```
pypdf
```

## How It Works

- Extracts text from PDF using pypdf
- Sends prompt to Ollama using subprocess
- Generates:
  - Summary (overview)
  - Context-based answers
- Restricts answers to document content only

## Limitations

- Currently sends a limited portion of the document (first ~4000 characters)
- Not a full retrieval-based RAG system
- Large PDFs may require chunking for better accuracy

## Future Improvements

- Chunk-based retrieval
- Embeddings + similarity search
- Streaming responses
- FastAPI backend
- Chat history memory
- UI version (Streamlit or React frontend)

## Example Use Case

- Research paper review
- Academic study
- Technical documentation exploration
- Quick PDF summarization

## Notes

- Runs fully offline after model download
- No token billing (local model)
- Performance depends on system RAM / CPU / GPU
