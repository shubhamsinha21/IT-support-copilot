## Build an Enterprise IT Support Agentic RAG Copilot.

- The system searches the trusted private
company knowledge base first. 

- It then evaluates the retrieved evidence before generating an answer. 

- If the private evidence is weak, the workflow can use Tavily web search. 

- If the evidence is still weak, the
system rewrites the query and retries instead of blindly answering

## Process

1. Employee asks a question

2. langgraph routes the request, decides that query should be answered from retrieved info, web search, external tool call

3. Retrieve relevant chunks from the private Pinocone knowldege base

4. Grade whether the private evidence is strong enough 

5. GOOD -> Generate a grounded answer from company knowledge

6. WEAK -> Search the web using Tavily

7. Grade the web evidence

8. If needed, rewrite the query and retry

9. Return the answer, *sources* and *decision trace*

### Agentic RAG vs Normal RAG

- Normal RAG follows a mostly fixed path: Question -> Retrieve -> Generate

- Agentic RAG follows a diverse path: 

i. Retrieve, grade and retry when necessary

ii. Consition langgraph routing

iii. Generate only after evidence evaluation

iv. Private KB first, web fallback when needed

### Product components and Tech:

**langgraph**: controls the agentic decision workflow

**Pinecone**: stores the company's private embedded knowledge

**HuggingFace Embeddings**: convert document chunks and queries into vectors

**Groq LLM**: performs routing, grading, query rewriting and grounded generation

**Tavily**: provides external web search when internal evidence is insufficient

**FastAPI**: exposes the applictaion through backend APIs

**HTML/CSS/Javascript UI**: gives employees a simple chat exerience and displays the execution trace

**SQLite audit logging**: records the decision path for basic debugging and transparency

**Document ingestion**: lets authorized staff add PDF, TXT, markdown and DOCX knowledge.

**Deployment (digital ocean)**: ai-native cloud platform and supports ci-cd architecture to make deployments

### Expected Business Value

- Reduce repetitive IT suport tickets

- help employees find answers faster

- use private company knowledge before public information

- reduce unsupported or hallucinated answers by grading evidence

- handle knowledge gaps through controlled web fallback

- make AI decisions easier to inspect through source and workflow traces

- allow the knowledge base to grow as authorized staff add new documents.

## Short glipmse of what a FDE perspective looks like in this scenario:
- From a problem statement to a usable solution:

1. knowledge ingestion
2. agentic workflow
3. API's
4. user interface
5. auditability
6. testing
7. packaging

```
Customer Problem -> Understand the Workflow -> Connect Company Knowledge ->
Build Agentic RAG -> Expose APIs -> Build the UI -> Test -> Deploy -> Observe ->
Improve
```

### Workflow Details

1. Router: classifies whether the question needs retrieval
2. KB Search: searches private indexed documents using vector retrieval
3. KB Grader: checks whether KB chunks are enough to answer
4. Web Search: uses tavily only when KB is insufficient
5. Web Grader: checks whether web search evidence is useful
6. Generator: produces a grounded answer and source type

## Langgraph Design
(state stores the facts needed for controleed decision making)

question: original user question
web_results: tavily search results
retry_count: prevents infinite loops
kb_docs: retrieved private documents
source_used: kb/web/both/none
answer: final grounded response

### Why tavily ?
(web search built for AI agents and RAG workflows)

1. Real-time search
2. LLM-readt results: easier to pass into generation
3. Fallback source: complements private knowledge
4. Industry pattern: internal search first, external search second

**Note**: First we have implemented the Agentic RAG architecture for our workflow. Then we build the actual product.

### Extra info
Why we are using constructor file ?

- we are using modular coding
- writing code as module
- separate out the folders
- we need this __init__.py file
- so python interpretor will understand that
- in this folder, you've some functions
- makes easier to import any other files from that folder
- this is called local package concept

### Points

1. While we are using production grade apps, we need to maintain a configuration file.

2. For this, we use a library called *pydantic-settings*

3. We are using sqlite3 because its free, but we must use a premium database while working at production level in a company.

4. In case of using fastapi and we need to create interface. so it is must to create template and static folders