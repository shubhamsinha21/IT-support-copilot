## Basic RAG
(Retrieval-Augmented Generation) adds external knowledge to an LLM answer.

```
User (question) -> Vector (search) -> Relevant (chunks) -> LLM (answer)
```

**Limitation** - a fixed RAG pipeline usually retrieves once and trusts whatever comes back.

1. missing knowledge
2. outdated knowledge
3. weak retrieval
4. no recovery

## Industry-style Agentic RAG
(Private knowledge first, web search only when needed)

```
Private KB (trused documents, sources, etc)
|
Agent decisions (route, grade, rewrite, fallback and stop)
|
Web search (real-time external knowledge using Tavily)
|
Grounded answer (cite whether answer came from KB or web)
```

**Note**: Do not search the public web until internal evidence is insufficient.


### Agentic RAG architecture with Tavily Search and Pinecone
![Architecture](RAG-architecture.png)