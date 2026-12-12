## Build an Enterprise IT Support Agentic RAG Copilot.

- The system searches the trusted private
company knowledge base first. 
- It then evaluates the retrieved evidence before generating an answer. 
- If the private evidence is weak, the workflow can use Tavily web search. 
- If the evidence is still weak, the
system rewrites the query and retries instead of blindly answering

**Process:**
1. Employee asks a question
2. langgraph routes the request, decides that query should be answered from retrieved info, web search, external tool call.
3. Retrieve relevant chunks from the private Pinocone knowldege base
4. Grade whether the private evidence is strong enough 
5A. GOOD -> Generate a grounded answer from company knowledge
6B. WEAK -> Search the web using Tavily
6. Grade the web evidence
7. If needed, rewrite the query and retry
8. Return the answer, *sources* and *decision trace*

### Agentic RAG vs Normal RAG
- Normal RAG follows a mostly fixed path: Question -> Retrieve -> Generate
- Agentic RAG follows a diverse path: 
-> Retrieve, grade and retry when necessary
-> Consition langgraph routing
-> Generate only after evidence evaluation
-> Private KB first, web fallback when needed

### Product components and Tech:
- langgraph: controls the agentic decision workflow

- Pinecone: stores the company's private embedded knowledge

- HuggingFace Embeddings: convert document chunks and queries into vectors

- Groq LLM: performs routing, grading, query rewriting and grounded generation

- Tavily: provides external web search when internal evidence is insufficient

- FastAPI: exposes the applictaion through backend APIs

- HTML/CSS/Javascript UI: gives employees a simple chat exerience and displays the execution trace

- SQLite audit logging: records the decision path for basic debugging and transparency

- Document ingenstion: lets authorized staff add PDF, TXT, markdown and DOCX knowledge.