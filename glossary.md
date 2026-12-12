# Glossary (Plain English)

Short, plain-English definitions of the key terms used in this book, in alphabetical order.

| Term | Plain-English meaning |
|---|---|
| **ACL (Access Control List)** | A list saying who may see a specific item, e.g. "Finance-Readers can read this file". |
| **Agent** | An LLM-powered program that can plan steps and call tools (search, APIs, code) to complete a task. |
| **Agentic retrieval** | Letting an LLM plan the search: split a hard question into sub-questions, search for each, and merge results. |
| **ANN (Approximate Nearest Neighbour)** | Fast search that finds *almost* the closest vectors, trading tiny accuracy loss for big speed gains. |
| **BM25** | The classic keyword-scoring formula: rewards documents that contain your rare words, with diminishing returns for repeats. |
| **Brute force (flat / exact) search** | Compare the question with every stored vector. Perfectly accurate, slow at large scale. |
| **Chunk / chunking** | A small piece of a document (and the act of cutting documents into pieces) so each can be embedded and searched. |
| **Cosine similarity** | Measures whether two vectors point in the same direction; the most common text-similarity measure. |
| **Cross-encoder** | A model that reads the question and a document together to judge relevance; used for reranking. |
| **Dimensions** | How many numbers a vector has (e.g., 1,536). |
| **DiskANN** | A graph-based vector index designed to keep most data on SSD instead of RAM, cutting memory cost at large scale. |
| **Embedding** | A vector created by an AI model that captures the meaning of content. |
| **Embedding model** | The AI model that turns text, images or other content into embeddings. |
| **Entra ID** | Microsoft's identity service (formerly Azure Active Directory) for users, groups and app identities. |
| **ETL (Extract, Transform, Load)** | Pipelines that copy data from sources, reshape it, and load it into another system. |
| **Evals (evaluation)** | Automated tests that score search and answer quality on a fixed set of questions. |
| **Faithfulness / groundedness** | Whether an AI answer only states things supported by the retrieved sources. |
| **Federated query** | Querying many live data sources through one engine without copying the data first. |
| **Golden set** | A curated list of realistic questions with known correct documents/answers, used for evals. |
| **GraphRAG** | RAG that uses a knowledge graph (entities and their relationships) to find and summarise information. |
| **HNSW** | A layered graph index — like motorways, main roads and local streets — that makes vector search fast; usually lives in RAM. |
| **Hybrid search** | Running keyword and vector search together and merging the results. |
| **IVF (Inverted File index)** | Groups vectors into clusters and searches only the nearest clusters. |
| **Knowledge base** | A managed collection of documents prepared for search (chunked, embedded, indexed). |
| **Knowledge graph** | A database of things and the relationships between them. |
| **Latency (p50 / p95 / p99)** | Response time for the typical, slow (95th percentile) and very slow (99th percentile) requests. |
| **LLM (Large Language Model)** | An AI model that reads and writes text, such as the models behind chat assistants. |
| **Managed identity** | An Azure identity for an app or service, so it can access resources without stored passwords. |
| **MCP (Model Context Protocol)** | An open standard for connecting AI agents to tools and data — like a USB-C port for AI tools. |
| **Metadata** | Labels stored with each chunk (source, date, tenant, access groups) used for filters, citations and security. |
| **MRR (Mean Reciprocal Rank)** | How high the first correct result appears, on average (1st = 1, 2nd = 0.5, 3rd = 0.33). |
| **Multi-tenancy** | One system serving many customers (tenants) while keeping their data separate. |
| **nDCG** | A ranking score that rewards putting the most relevant results at the top. |
| **Precision@K** | Of the top K results, the share that are actually relevant. |
| **Prompt injection** | Hidden instructions in user input or retrieved documents that try to make the AI misbehave. |
| **Purview** | Microsoft's data governance and security suite (classification, sensitivity labels, DLP, audit). |
| **Quantization** | Storing vectors with fewer bits (like a smaller JPEG) to save memory, with a small accuracy cost. |
| **RAG (Retrieval-Augmented Generation)** | Find relevant documents first, then let an LLM answer using them — an open-book exam. |
| **RBAC (Role-Based Access Control)** | Granting permissions through roles or groups instead of to each person individually. |
| **Recall / Recall@K** | Of the items that should be found, the share that actually appear (in the top K). |
| **Reranker** | A slower, smarter model that re-orders the top search results for better relevance. |
| **Row-level security (RLS)** | Database rules that limit which rows each user can see. |
| **RRF (Reciprocal Rank Fusion)** | A simple way to merge ranked lists: items high in either list rise; items high in both rise most. |
| **Semantic ranker** | Azure AI Search's managed reranking feature. |
| **Semantic search** | Search by meaning using embeddings, not just matching words. |
| **Sparse vector** | A vector that is mostly zeros, one slot per word; behaves like smart keyword search. |
| **TCO (Total Cost of Ownership)** | All costs over time: infrastructure, licences, people and operations. |
| **Vector** | An ordered list of numbers; in this book, usually an embedding. |
| **Vector database** | A database designed to store vectors and search them quickly, with metadata, updates and security. |
| **Vector index** | A data structure (e.g., HNSW, IVF, DiskANN) that speeds up vector search. |

---
[Back to Table of Contents](README.md)
