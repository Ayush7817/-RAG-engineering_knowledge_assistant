# Engineering Knowledge Assistant

An engineering documentation assistant that uses retrieval-augmented generation (RAG) to answer questions about LangGraph. The project loads Markdown documentation, splits it into chunks, creates embeddings with Ollama, stores vectors in a local Qdrant database, and generates answers with an Ollama chat model.

## Project Goal

Built an engineering documentation copilot that answers
LangGraph-related questions using Retrieval-Augmented
Generation (RAG), local embedding models, Qdrant vector
search, and Qwen-based answer generation.

## Features

- Loads Markdown files from `documents/langGraph`
- Splits documents into overlapping chunks
- Generates 768-dimensional embeddings with `nomic-embed-text`
- Stores and searches document vectors with local Qdrant
- Uses LangGraph to orchestrate ingestion and retrieval workflows
- Retrieves the five most relevant chunks for each query
- Generates grounded answers with `qwen3.5:4b`
- Uses Qdrant's HNSW-based Approximate Nearest Neighbor (ANN) search for efficient semantic retrieval

## Technology Stack

- Python 3.13+
- LangChain and LangGraph
- Ollama
- Qdrant
- FastAPI
- Pydantic

## Concepts Implemented

- Retrieval-Augmented Generation (RAG)
- Semantic Search
- Dense Embeddings
- Vector Databases
- Approximate Nearest Neighbor Search
- HNSW Indexing
- Context Grounding
- LangGraph Workflow Orchestration
- Local LLM Deployment

## Project Structure

```text
.
├── documents/
│   └── langGraph/          # Source Markdown documentation
├── src/
│   └── engineering_knowledge_assistant/
│       ├── graphs/         # Ingestion and retrieval LangGraph workflows
│       ├── ingestion/      # Document loading, chunking, embeddings, and Qdrant storage
│       ├── nodes/          # Workflow node implementations
│       ├── retrieval/      # Query embedding, context building, and answer generation
│       └── utils/          # Ollama model configuration
├── vectorStore/            # Local Qdrant data
├── pyproject.toml
└── test.py                 # Ollama embedding smoke test
```

## Architecture

### Current Architecture

```mermaid
flowchart LR
    subgraph Ingestion["Ingestion Pipeline"]
        MD["LangGraph Markdown<br/>documentation"]
        Loader["Document Loader"]
        Chunks["Recursive Text Splitter<br/>1000 characters / 200 overlap"]
        EmbedDocs["Ollama Embeddings<br/>nomic-embed-text"]
        Qdrant["Local Qdrant<br/>langgraph_docs collection"]

        MD --> Loader
        Loader --> Chunks
        Chunks --> EmbedDocs
        EmbedDocs --> Qdrant
    end

    subgraph Retrieval["Retrieval Pipeline"]
        User["User Question"]
        EmbedQuery["Query Embedding<br/>nomic-embed-text"]
        Search["Semantic Vector Search<br/>Top 5"]
        Context["Context Builder"]
        LLM["Ollama Chat Model<br/>qwen3.5:4b"]
        Answer["Generated Answer"]

        User --> EmbedQuery
        EmbedQuery --> Search
        Qdrant --> Search
        Search --> Context
        Context --> LLM
        LLM --> Answer
    end

    LangGraph["LangGraph Workflow"]
    LangGraph -. orchestrates .-> Loader
    LangGraph -. orchestrates .-> Search
```

### Planned Retrieval Architecture

```mermaid
flowchart LR
    User["User Query"]
    MQ["Multi-Query LLM<br/>Generate related queries"]
    Hybrid["Hybrid Retriever"]
    Semantic["Semantic Vector Search"]
    BM25["BM25 Keyword Search"]
    Fusion["Result Merge and<br/>Deduplication"]
    Reranker["Cross-Encoder Reranker"]
    Context["Context Builder"]
    LLM["Answer Generation LLM"]
    Answer["Final Answer"]

    User --> MQ
    MQ --> Semantic
    MQ --> BM25
    Semantic --> Hybrid
    BM25 --> Hybrid
    Hybrid --> Fusion
    Fusion --> Reranker
    Reranker --> Context
    Context --> LLM
    LLM --> Answer
```

## Prerequisites

Install the following before running the project:

- Python 3.13 or newer
- [uv](https://docs.astral.sh/uv/)
- [Ollama](https://ollama.com/)

Start Ollama and download the required models:

```powershell
ollama pull nomic-embed-text
ollama pull qwen3.5:4b
```

## Installation

Clone the repository and install the project dependencies:

```powershell
git clone https://github.com/Ayush7817/-RAG-engineering_knowledge_assistant.git
cd "-RAG-engineering_knowledge_assistant"
uv sync
```

The virtual environment is created and managed by `uv`.

## Usage

### 1. Build the vector store

Run the ingestion workflow to load the Markdown files, create chunks and embeddings, and populate the local `langgraph_docs` collection:

```powershell
uv run python -m engineering_knowledge_assistant.graphs.ingestion_graph
```

The vector database is stored in `vectorStore/`. Running ingestion again recreates the collection before inserting the new points.

### 2. Ask a question

Run the retrieval workflow:

```powershell
uv run python -m engineering_knowledge_assistant.graphs.retrieval_graph
```

The default module query is:

```text
How can I build a frontend that visualizes the execution of a LangGraph workflow in real time?
```

The workflow embeds the question, retrieves the five closest chunks from Qdrant, builds the context, and prints the generated answer.

### 3. Test the embedding model

The included smoke test verifies that Ollama embeddings are available:

```powershell
uv run python test.py
```

## Example

### Query

```text
How can I build a frontend that visualizes the execution of a LangGraph workflow in real time?
```

### Answer

```text
LangGraph supports real-time workflow visualization through its frontend SDK. The UI can mirror graph structures such as nodes, state keys, checkpoints, interrupts, subgraphs, and streamed messages.
```

## Changing the Query

Update the `user_query` value in `retrieval_graph.py`:

```python
graph.invoke(
    {
        "user_query": "Your question here"
    }
)
```

## Configuration

The main defaults are defined in the source code:

| Setting | Default | Location |
|---|---|---|
| Documentation directory | `documents/langGraph` | `ingestion/loader.py` |
| Chunk size | `1000` characters | `ingestion/chunks.py` |
| Chunk overlap | `200` characters | `ingestion/chunks.py` |
| Embedding model | `nomic-embed-text` | `utils/embedder.py` |
| Embedding dimensions | `768` | `ingestion/vectorDB.py` |
| Chat model | `qwen3.5:4b` | `utils/llm.py` |
| Collection name | `langgraph_docs` | Ingestion and retrieval graphs |
| Retrieval limit | `5` chunks | `retrieval/search_vectorDB.py` |

## How It Works

### Ingestion

1. Load all `*.md` files from `documents/langGraph`.
2. Attach source filename and category metadata.
3. Split each document into 1000-character chunks with 200-character overlap.
4. Generate document embeddings in batches.
5. Store chunks and embeddings in the local Qdrant collection.

### Retrieval

1. Embed the user's question with `nomic-embed-text`.
2. Search the local Qdrant collection for the closest matches.
3. Combine retrieved text and source paths into a context string.
4. Ask `qwen3.5:4b` to answer from that context.
5. Print the answer to the terminal.

## RAG V2 Roadmap

The next phase of the project will improve retrieval quality through the following pipeline:

1. **Multi-query generation**
   - Use a separate LLM to generate multiple related queries from the user's original question.
   - Retrieve documents for each generated query to capture different wording and perspectives.
   - Deduplicate the combined retrieved results before reranking.

2. **Hybrid search**
   - Combine semantic vector search with BM25 keyword search.
   - Merge both retrieval result sets to improve recall for concepts, names, and exact technical terms.
   - Tune a weighted hybrid ranking strategy across semantic and lexical relevance.

3. **Cross-encoder reranking**
   - Rerank the top-k documents returned by hybrid search with a cross-encoder model.
   - Score each query-document pair jointly so that the reranker can better identify relevant context.
   - Select only the highest-quality reranked documents for answer generation.

The planned retrieval flow is:

```text
User query
   -> Multi-query generation
   -> Semantic search + BM25 hybrid search
   -> Cross-encoder reranking
   -> Context assembly
   -> Answer generation
```