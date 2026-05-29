# LLM-Based Requirement Analyzer with RAG

## Overview

A GenAI-powered requirement analysis platform built using:

- Phi-3 (Ollama)
- FastAPI
- ChromaDB
- Sentence Transformers
- Retrieval-Augmented Generation (RAG)

The system converts natural-language software requirements into structured machine-readable JSON.

## Architecture

Requirement
↓
Embeddings
↓
ChromaDB
↓
RAG
↓
Phi-3
↓
Structured JSON Output

## Features

- Requirement Analysis
- Semantic Search
- Vector Database
- RAG
- FastAPI APIs
- Validation Pipeline

## Tech Stack

- Python
- FastAPI
- Ollama
- Phi-3
- ChromaDB
- Sentence Transformers

## Run

```bash
pip install -r requirements.txt

ollama pull phi3

uvicorn api:app --reload
```

Open:

http://127.0.0.1:8000/docs