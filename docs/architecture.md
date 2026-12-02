
# CloudMind AI — System Architecture

## Global Architecture

```mermaid
flowchart TB
    User([User])

    subgraph Frontend
        UI[React Dashboard and Chat]
        Nginx[Nginx Web Server]
        UI --> Nginx
    end

    subgraph Backend
        API[FastAPI]
        Analytics[Cost Analytics]
        RAG[RAG Pipeline]
        API --> Analytics
        API --> RAG
    end

    subgraph Data Layer
        DB[(PostgreSQL + pgvector)]
        CSV[Cloud Cost Datasets]
        KB[Knowledge Base]
    end

    subgraph AI Layer
        Embeddings[Sentence Transformers]
        LLM[Ollama LLM]
    end

    User --> Nginx
    Nginx --> UI
    UI -->|HTTP API| API

    Analytics --> DB
    CSV --> DB

    RAG --> Embeddings
    RAG --> DB
    RAG --> KB
    RAG --> LLM
```

## Main Components

| Component | Responsibility |
|---|---|
| React Frontend | Dashboard and conversational interface |
| FastAPI | Backend API and application logic |
| PostgreSQL | Store cloud cost data |
| pgvector | Store and retrieve document embeddings |
| Data Pipeline | Process and load cloud cost datasets |
| RAG Pipeline | Retrieve relevant knowledge and generate answers |
| Sentence Transformers | Generate text embeddings |
| Ollama | Run the local language model |

## Main Workflows

### 1. Cost Analytics
Cloud cost datasets are processed through the data pipeline and stored in PostgreSQL. The backend exposes analytical results to the dashboard.

### 2. RAG Question Answering
The user submits a question through the chat interface. The RAG pipeline retrieves relevant knowledge, uses the language model to generate an answer, and returns the response with its sources.

## Deployment

The application is designed to run locally using Docker Compose, with separate services for the frontend, backend, and PostgreSQL database.
