# CloudMind AI

**An AI-powered FinOps assistant for cloud cost analysis and optimization.**

CloudMind AI combines cloud cost analytics with Retrieval-Augmented Generation (RAG) to help users understand infrastructure spending, identify cost optimization opportunities, and get contextual answers to cloud-related questions.

## Key Features

- **Cost Analytics:** Monitor cloud spending, monthly trends, resource costs, and environment distribution.
- **Cost Anomaly Detection:** Identify unusual variations in cloud expenses.
- **AI Assistant (RAG):** Ask questions about cloud cost optimization and receive context-aware answers based on a knowledge base.
- **Interactive Dashboard:** Visualize cloud costs through charts, metrics, and resource tables.
- **Data Pipeline:** Extract, transform, validate, and load cloud cost data.
- **Containerized Architecture:** Run the application and its services using Docker Compose.

## Tech Stack

| Category | Technologies |
|---|---|
| Backend | Python, FastAPI |
| Frontend | React, TypeScript, Vite |
| Database | PostgreSQL, pgvector |
| AI / RAG | Sentence Transformers, Ollama |
| Data Engineering | Pandas, SQL |
| Visualization | Recharts |
| Infrastructure | Docker, Docker Compose |

## Architecture

CloudMind AI follows a modular architecture composed of:

- **Frontend:** Interactive dashboard and conversational interface.
- **Backend API:** Cost analytics and RAG services.
- **Data Layer:** PostgreSQL database with vector search capabilities.
- **AI Layer:** Document retrieval, embeddings, and LLM-based response generation.
- **Data Pipeline:** Processing and validation of cloud cost datasets.

## Project Structure

```text
cloudmind-ai/
├── analytics/       # Cloud cost analytics
├── api/             # FastAPI application and endpoints
├── core/            # Configuration and shared services
├── data/            # Datasets and knowledge base
├── evaluation/      # RAG evaluation
├── frontend/        # React application
├── pipeline/        # Data processing pipeline
├── rag/             # RAG components
├── scripts/         # Utility and execution scripts
├── sql/             # SQL scripts
├── tests/           # Automated tests
├── docs/            # Project documentation
├── Dockerfile
├── docker-compose.yml
└── requirements.txt
```

## Getting Started

### Prerequisites

- Docker Desktop
- Docker Compose

### Installation

Clone the repository:

```bash
git clone https://github.com/mnajimi10/CloudMind-AI.git
cd CloudMind-AI
```

Configure your environment variables using the provided `.env.example` file.

Start the application:

```bash
docker compose up -d --build
```

Access the application:

- **Frontend:** http://localhost:3000
- **Backend API:** http://localhost:8000
- **API Documentation:** http://localhost:8000/docs

## Project Status

CloudMind AI is a local end-to-end AI and FinOps project. It combines data engineering, cloud cost analytics, and RAG-based question answering in a containerized application.

## Future Improvements

- Advanced conversational capabilities.
- Enhanced cloud cost optimization recommendations.
- Additional cloud provider integrations.

## Author

Developed as a personal project focused on Data Engineering, Artificial Intelligence, and Cloud FinOps.