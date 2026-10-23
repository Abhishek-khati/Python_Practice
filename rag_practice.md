# RAG Learning Notes: Retrieval Techniques and Quality Improvement

## 1. What is RAG?

RAG stands for **Retrieval-Augmented Generation**. It is a technique that allows a Large Language Model (LLM) to answer questions using information retrieved from external documents or data sources.

Instead of relying only on the knowledge learned during training, RAG retrieves relevant information and provides it to the LLM as context.

### Basic RAG Pipeline

1. Load documents.
2. Split documents into smaller chunks.
3. Convert chunks into embeddings.
4. Store embeddings in a vector database.
5. Retrieve relevant chunks for a user's question.
6. Pass the retrieved context to the LLM.
7. Generate an answer based on the available context.

**Example:** A user uploads college notes and asks, "What is the exam fee?" The system searches the notes and generates an answer using the relevant information.

---

## 2. Embeddings

Embeddings are numerical representations of text that help computers compare meaning and similarity.

For example, these two questions have similar meanings:

- "What is the exam fee?"
- "How much do I need to pay for the examination?"

A semantic embedding model may represent these questions as vectors that are close to each other.

Embeddings are useful for semantic search, document retrieval, recommendation systems, and other language-based applications.

---

## 3. Vector Databases

A vector database stores and searches vector representations called embeddings.

Examples include:

- FAISS
- Chroma
- Pinecone
- Weaviate

In a RAG application, document chunks are converted into embeddings and stored in a vector database. When a user asks a question, the system searches for similar chunks.

### Similarity Search

Similarity search finds chunks that are most similar to the user's query.

One commonly used similarity measure is **cosine similarity**.

The `k` parameter controls how many results to retrieve.

```python
retrieved_docs = vector_store.similarity_search(
    question,
    k=3
)
```

Here, `k=3` means the system retrieves up to three relevant document chunks.

A higher `k` can provide more context but may also introduce irrelevant information.

---

## 4. Document Loading and Chunking

Documents are usually split into smaller pieces called chunks before creating embeddings.

Example using LangChain:

```python
from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter

loader = PyPDFLoader("college_notes.pdf")
documents = loader.load()

splitter = RecursiveCharacterTextSplitter(
    chunk_size=800,
    chunk_overlap=100
)

chunks = splitter.split_documents(documents)
```

### Chunk Size

`chunk_size` controls the approximate maximum size of each chunk.

- Small chunks may miss important context.
- Large chunks may contain irrelevant information.
- The best size depends on the document and the questions users ask.

### Chunk Overlap

`chunk_overlap` repeats some text between consecutive chunks to preserve context when a relevant passage crosses a chunk boundary.

For example:

```python
chunk_size=800
chunk_overlap=100
```

These are starting values, not universal best settings. They should be tested against realistic questions.

---

## 5. Generating Answers from Retrieved Context

After retrieving relevant chunks, the application passes them to an LLM.

```python
from langchain_openai import ChatOpenAI

llm = ChatOpenAI(
    model="gpt-4.1-mini",
    temperature=0
)

context = "\n\n".join(
    doc.page_content for doc in retrieved_docs
)

prompt = f"""
Answer the question using only the context below.
If the answer is not present, say you don't know.

Context:
{context}

Question:
{question}
"""

response = llm.invoke(prompt)

print(response.content)
```

### Important Points

- The context should contain relevant information.
- The prompt should instruct the model not to invent missing facts.
- `temperature=0` encourages more consistent outputs, but does not guarantee correctness.
- API keys should be stored securely in environment variables, not hardcoded in source code.
- API calls may incur costs.

---

## 6. Improving Retrieval Quality

A RAG application does not become reliable simply because it uses embeddings. Retrieval settings must be tested and improved.

### A. Chunk Size

Experiment with different chunk sizes to determine which one retrieves the most useful context.

### B. Top-K Value

The `k` value controls how many chunks are retrieved.

- Low `k`: less context and potentially fewer irrelevant chunks.
- High `k`: more context but potentially more noise and token usage.

### C. Metadata

Metadata provides additional information about a document or chunk.

Examples:

- Source filename
- Page number
- Department
- Document year
- Document category

Metadata can help filter retrieval results and track where an answer came from.

### D. Evaluation

Create approximately 20–30 realistic test questions and compare the retrieved results with the expected source passages.

Evaluate three main areas:

1. **Retrieval relevance:** Did the system retrieve useful chunks?
2. **Faithfulness or groundedness:** Is the answer supported by the retrieved context?
3. **Answer correctness:** Is the final answer factually correct according to the source?

---

## 7. Keyword Search vs Semantic Search

### Keyword Search

Keyword search looks for exact words or matching terms.

It is useful for:

- Product IDs
- Error codes
- Exact names
- Technical identifiers
- Specific terms that must match

Example: Searching for `ERR-404-A17`.

### Semantic Search

Semantic search uses embeddings to find text with similar meaning, even when the exact words are different.

It is useful for:

- Natural-language questions
- Paraphrased queries
- Meaning-based document search

Example: Searching for "How can I pay my examination fee?" may retrieve a passage containing "Examination fee payment procedure."

### Comparison

| Feature | Keyword Search | Semantic Search |
|---|---|---|
| Main approach | Matches terms | Matches meaning |
| Exact IDs and codes | Often effective | May be less reliable |
| Paraphrased questions | May miss results | Often effective |
| Embeddings required | No | Usually yes |
| Example | BM25 | Embedding similarity |

---

## 8. Hybrid Retrieval

**Hybrid retrieval combines keyword search and semantic search** to benefit from both approaches.

A hybrid system can find exact matches through keyword search while also retrieving passages that match the meaning of a question.

### Example

Suppose a user asks:

"What does error code ERR-404-A17 mean?"

- Keyword search can locate the exact error code.
- Semantic search can retrieve explanations that describe the same error in different words.
- Hybrid retrieval combines the candidate results from both searches.

A ranking or score-fusion method, such as Reciprocal Rank Fusion (RRF), can combine ranked result lists.

### Benefits

- Better coverage of exact terms and semantic matches.
- Can improve retrieval for technical documents.
- Useful when users ask questions containing both identifiers and natural language.

Hybrid retrieval is not guaranteed to outperform every individual method. It should be evaluated on the application's actual queries.

---

## 9. Reranking

**Reranking improves the ordering of retrieved candidates.**

A retrieval system first finds a group of potentially relevant chunks. A reranker then scores these candidates against the user's question and reorders them.

### Example

Initial search results:

1. Chunk A — somewhat relevant
2. Chunk B — highly relevant
3. Chunk C — less relevant

After reranking:

1. Chunk B — highly relevant
2. Chunk A — somewhat relevant
3. Chunk C — less relevant

The LLM can then receive the best-ranked chunks as context.

A cross-encoder is one type of model that can be used for reranking.

### Important Difference

- **Retrieval:** Finds candidate documents.
- **Reranking:** Reorders the candidates that have already been retrieved.
- **Generation:** Uses the selected context to produce the answer.

Reranking cannot reliably recover a relevant document that was never included in the candidate set. It may also add latency and computational cost.

---

## 10. When to Use Each Search Method

| Situation | Suitable Approach |
|---|---|
| Searching for an exact product ID | Keyword search |
| Asking a question in different words | Semantic search |
| Searching technical documents containing IDs and explanations | Hybrid retrieval |
| Initial results contain many irrelevant or poorly ordered chunks | Reranking |
| Building a high-quality document Q&A system | Test semantic, hybrid, and reranked retrieval |

The best approach depends on the dataset, query types, latency requirements, and evaluation results.

---

## 11. Practical Lessons Learned

- RAG connects external information with LLM-based answer generation.
- Embeddings represent text as numerical vectors.
- Vector databases support similarity-based retrieval.
- Chunk size and overlap affect the context available to the LLM.
- The top-K value controls how many chunks are retrieved.
- Metadata helps filter documents and identify their sources.
- Retrieval relevance, faithfulness, and answer correctness are different evaluation dimensions.
- Keyword search is useful for exact terms, while semantic search is useful for meaning-based queries.
- Hybrid retrieval combines keyword and semantic approaches.
- Reranking improves the ordering of retrieved candidates.
- Better retrieval can improve RAG quality, but it does not guarantee a correct answer.

## 12. Next Learning Steps

The next stage is to build a practical RAG application that includes:

1. Source citations and PDF page references.
2. A fallback response when the answer is missing from the documents.
3. Basic error handling.
4. A clean project folder structure.
5. Hybrid retrieval and reranking implementation.
6. Evaluation using a test-question dataset.
7. A simple interface for asking questions about uploaded documents.

**Project goal:** Build a document question-answering application that retrieves relevant passages, provides evidence for its answers, and avoids inventing information when the source does not contain the answer.
