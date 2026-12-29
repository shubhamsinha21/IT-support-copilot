# IT Support Copilot

An Agentic RAG-powered IT support assistant designed to help employees find reliable answers from internal company documentation and external information sources.

The project explores how LLMs, semantic search, and agentic workflows can work together to build a practical knowledge assistant using an independently designed architecture.

## Overview

IT support teams frequently handle repetitive questions related to account access, VPN configuration, password policies, software installation, troubleshooting, and internal procedures.

Employees often struggle to locate the correct documentation, while conventional chatbots may generate answers without sufficient supporting evidence.

**IT Support Copilot** aims to address these challenges through an intelligent retrieval and decision-making workflow.

Instead of blindly retrieving documents and generating an answer, the system evaluates the available information and determines what action should happen next.

## Key Objectives

- Retrieve relevant information from a private company knowledge base.
- Evaluate retrieved documents before generating responses.
- Use external web search when internal information is insufficient.
- Rewrite queries and retry retrieval when necessary.
- Generate answers grounded in available evidence.
- Provide visibility into the agent's execution process.
- Support document ingestion to expand the knowledge base.

## Architecture

The application is designed around the following components:

| Component | Technology | Responsibility |
|---|---|---|
| Agent orchestration | LangGraph | Manage workflow state, routing and conditional execution |
| LLM inference | Groq | Handle reasoning, classification, grading and answer generation |
| Embeddings | Hugging Face Sentence Transformers | Convert text into semantic vectors |
| Embedding model | all-MiniLM-L6-v2 | Generate 384-dimensional embeddings locally |
| Vector database | Pinecone | Store and retrieve document embeddings |
| Web search | Tavily | Retrieve relevant information from external sources |
| Backend | FastAPI | Expose application APIs |
| Frontend | HTML, CSS, JavaScript | Provide the user interface |
| Audit storage | SQLite | Store basic execution and decision records |
| Deployment | Docker | Package the application for deployment |

## Agentic RAG Workflow

The system is designed to make retrieval and response decisions dynamically.

```text
                    User Question
                          |
                          v
                  Intent Classification
                          |
              +-----------+-----------+
              |                       |
              v                       v
        Direct Response         IT Support Query
                                      |
                                      v
                              Private KB Retrieval
                                      |
                                      v
                              Evidence Evaluation
                                      |
                         +------------+------------+
                         |                         |
                         v                         v
                  Relevant Evidence         Weak Evidence
                         |                         |
                         v                         v
                  Generate Answer           Tavily Web Search
                                                   |
                                                   v
                                           Web Evidence Grading
                                                   |
                                      +------------+------------+
                                      |                         |
                                      v                         v
                               Relevant Results          Weak Results
                                      |                         |
                                      v                         v
                               Web-grounded Answer       Query Rewriting
                                                                |
                                                                v
                                                        Retrieval Retry
                                                                |
                                                                v
                                                       Retry Limit Check
                                                                |
                                                                v
                                                    Insufficient Evidence
```

### What makes the workflow agentic?

A conventional RAG pipeline generally follows:

```text
Question → Retrieval → Answer Generation
```

This project introduces additional decision-making stages:

1. Classify the incoming question.
2. Decide whether retrieval is necessary.
3. Retrieve relevant private knowledge.
4. Evaluate the quality of retrieved evidence.
5. Select an appropriate information source.
6. Rewrite weak queries when needed.
7. Retry retrieval within a defined limit.
8. Generate an evidence-grounded response.

The workflow uses conditional transitions to determine its next action rather than following one fixed retrieval sequence.

## Knowledge Ingestion Pipeline

Company documents are processed before being stored in the vector database.

```text
Company Documents
       |
       v
Document Loading
       |
       v
Text Extraction
       |
       v
Text Cleaning
       |
       v
Document Chunking
       |
       v
Hugging Face Embeddings
       |
       v
Pinecone Vector Database
```

The embedding model runs locally through Sentence Transformers, so document embeddings do not require OpenAI embedding APIs.

## Example Use Cases

### 1. Internal Knowledge Retrieval

**Question:** How do I connect to the company VPN from home?

Expected behavior:
- Search the private knowledge base.
- Evaluate the retrieved instructions.
- Generate an answer using relevant internal documentation.
- Avoid unnecessary external searches.

### 2. Company Policy Assistance

**Question:** Can IT support ask me to share my MFA code?

Expected behavior:
- Retrieve the relevant security policy.
- Evaluate the supporting evidence.
- Explain the policy using the internal documentation.

### 3. External Information Retrieval

**Question:** What is the latest Microsoft Teams outage guidance?

Expected behavior:
- Check whether the private knowledge base contains sufficient information.
- Use Tavily when internal evidence is insufficient.
- Evaluate external search results.
- Provide an answer with appropriate source attribution and an external-information disclaimer.

### 4. Query Rewriting

**Question:** My work communication application is behaving strangely after an update. What should I do?

Expected behavior:
- Attempt retrieval using the original question.
- Evaluate the retrieved evidence.
- Rewrite the query if necessary.
- Retry retrieval within a controlled limit.

### 5. Direct Conversation

**Question:** Hello!

Expected behavior:
- Respond directly without unnecessarily invoking vector retrieval or web search.

## Planned Project Structure

```text
IT-support-copilot/
│
├── app/
│   ├── api/
│   │   └── routes.py
│   │
│   ├── core/
│   │   ├── config.py
│   │   └── logging.py
│   │
│   ├── rag/
│   │   ├── state.py
│   │   ├── vectorstore.py
│   │   └── workflow.py
│   │
│   ├── services/
│   │   ├── audit.py
│   │   └── ingestion.py
│   │
│   └── main.py
│
├── data/
│   └── sample_kb/
│       ├── company_it_handbook.md
│       └── service_desk_runbook.md
│
├── static/
│   ├── css/
│   │   └── style.css
│   └── js/
│       └── app.js
│
├── templates/
│   └── index.html
│
├── tests/
│   └── test_ingestion.py
│
├── uploads/
│
├── notebooks/
│   └── Agentic_RAG.ipynb
│
├── .env.example
├── .gitignore
├── Dockerfile
├── ingest_sample_kb.py
├── requirements.txt
├── run.py
├── pyproject.toml
└── README.md
```

*This is the proposed target structure. Files and features will be added as development progresses.*

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/shubhamsinha21/IT-support-copilot.git

cd IT-support-copilot
```

### 2. Set up the environment

This project uses `uv` for Python dependency management.

```bash
uv sync
```

Activate the virtual environment if you want to work directly inside it:

```bash
source .venv/bin/activate
```

### 3. Configure environment variables

Create a `.env` file in the project root.

```env
# Groq LLM
GROQ_API_KEY=your_groq_api_key
GROQ_MODEL=your_supported_groq_model

# Tavily Search
TAVILY_API_KEY=your_tavily_api_key

# Pinecone
PINECONE_API_KEY=your_pinecone_api_key
PINECONE_INDEX_NAME=it-support-kb
PINECONE_NAMESPACE=it-support-copilot

# Hugging Face Embeddings
EMBEDDING_MODEL=sentence-transformers/all-MiniLM-L6-v2

# Application
APP_ENV=development
ADMIN_API_KEY=your_admin_api_key
```

Obtain API credentials from:

- Groq: https://console.groq.com/
- Pinecone: https://app.pinecone.io/
- Tavily: https://app.tavily.com/

The Hugging Face Sentence Transformers model can run locally and does not require an OpenAI API key.

### 4. Prepare the knowledge base

Add the sample company documents to the knowledge base and run the ingestion pipeline once its implementation is available.

```bash
uv run python ingest_sample_kb.py
```

### 5. Run the application

```bash
uv run python run.py
```

Once the FastAPI application is implemented and running, access:

```text
http://127.0.0.1:8000
```

API documentation:

```text
http://127.0.0.1:8000/docs
```

## API Design

The planned backend exposes the following endpoints:

| Method | Endpoint | Purpose |
|---|---|---|
| GET | `/api/health` | Check application health |
| POST | `/api/chat` | Submit a question to the copilot |
| POST | `/api/ingest` | Upload and index a company document |

The ingestion endpoint is intended for authorized users and will require API-key validation.

## Security Considerations

The project will incorporate basic security practices:

- Store API credentials in environment variables.
- Exclude `.env` and uploaded sensitive documents from Git.
- Protect document ingestion endpoints.
- Validate uploaded document types and sizes.
- Avoid exposing private document content unnecessarily.
- Keep retrieval and execution logs free of sensitive information.

This is a learning and demonstration project, not a certified enterprise security solution.

## Development Roadmap

| Phase | Focus |
|---|---|
| 1 | Document extraction, chunking and vector indexing |
| 2 | Agentic RAG graph and conditional routing |
| 3 | Document relevance grading and query rewriting |
| 4 | External search fallback using Tavily |
| 5 | Grounded answer generation and source attribution |
| 6 | Evaluation and execution tracing |
| 7 | FastAPI backend integration |
| 8 | Frontend development |
| 9 | Document upload and ingestion |
| 10 | Testing, security improvements and deployment |

## Project Status

**Currently in development.** yes

The initial work focuses on understanding and implementing the document ingestion and semantic retrieval pipeline. Additional agentic capabilities and application components will be developed incrementally.

## Acknowledgements

This project is independently developed as a practical exploration of Agentic RAG, LangGraph, semantic retrieval and AI application engineering.

Official documentation and educational resources are used as learning references. The implementation, application design, sample knowledge base and evaluation scenarios are developed for this project.
