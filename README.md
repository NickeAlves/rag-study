# RAG Study

Exploring **Retrieval-Augmented Generation (RAG)** and how it can be used to build intelligent knowledge bases from external sources.

The goal of this project is to understand the fundamentals of RAG, experiment with its core components, and explore how this architecture can be applied to create comprehensive knowledge bases about companies, individuals, and other topics.

---

## About the Project

Retrieval-Augmented Generation (RAG) is an AI architecture that combines information retrieval with Large Language Models (LLMs).

Instead of relying exclusively on the knowledge learned during model training, RAG retrieves relevant information from an external knowledge source and provides it as context to the LLM when generating an answer.

This repository contains practical experiments to explore the main components of a RAG pipeline.

## How It Works

The current example implements the following workflow:

1. **Document Loading:** Extracts content from a web page using `WebBaseLoader`.
2. **Text Splitting:** Divides the extracted content into smaller chunks using `RecursiveCharacterTextSplitter`.
3. **Embedding Generation:** Converts text chunks into vector representations using Ollama embeddings.
4. **Vector Storage:** Stores the embeddings in ChromaDB.
5. **Retrieval:** Retrieves relevant document chunks based on the user's question.
6. **Generation:** Sends the retrieved context to an LLM, which generates an answer based on the provided information.

### RAG Pipeline

![alt text](rag-pipeline.png)

## Technologies Used

| Technology       | Purpose                              |
| ---------------- | ------------------------------------ |
| Python           | Main programming language            |
| LangChain        | RAG pipeline orchestration           |
| Ollama           | Local LLM and embedding execution    |
| Llama 3.2        | Language model for answer generation |
| Nomic Embed Text | Text embedding model                 |
| ChromaDB         | Vector database                      |
| BeautifulSoup4   | HTML content parsing                 |

## Project Structure

```text
rag-study/
│
├── .gitignore          # Git ignored files
├── main.py             # Basic RAG implementation
├── README.md           # Project documentation
└── requirements.txt    # Python dependencies

```

## Installation and Setup

### Prerequisites

Before running the project, make sure you have:

- Python 3.10 or later
- Git
- Ollama installed

### 1. Clone the repository

```bash
git clone https://github.com/NickeAlves/rag-study.git

cd rag-study
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

Activate the environment:

**Windows:**

```bash
.venv\Scripts\activate
```

**Linux / macOS:**

```bash
source .venv/bin/activate
```

### 3. Install Python dependencies

```bash
pip install -r requirements.txt
```

### 4. Install Ollama models

Download and install Ollama from:

https://ollama.com/download

Then download the models required by the project:

```bash
ollama pull llama3.2
```

```bash
ollama pull nomic-embed-text
```

Make sure Ollama is running before executing the application.

## Running the Project

Execute the main:

```bash
python main.py
```

The script will:

- Load an online article.
- Split its content into smaller chunks.
- Generate embeddings using `nomic-embed-text`.
- Store the vectors in ChromaDB.
- Retrieve relevant information.
- Generate an answer using `llama3.2`.

The current example asks:

```text
What is task decomposition?
```

The answer is generated using the retrieved content as context.

## Learning Resources

The project is inspired by the following resources:

- [Building Effective Agents – Lilian Weng](https://lilianweng.github.io/posts/2023-06-23-agent/)
- [LangChain Documentation](https://python.langchain.com/docs/introduction/)
- [Ollama Documentation](https://docs.ollama.com/)
- [Chroma Documentation](https://docs.trychroma.com/)

---

_This repository is part of my learning journey into Retrieval-Augmented Generation, Large Language Models, and AI-powered knowledge systems._
