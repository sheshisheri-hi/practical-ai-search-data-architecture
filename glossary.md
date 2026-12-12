# Glossary (Plain English)

Short, plain-English definitions of the key terms used in this book, in alphabetical order.

| Term | Plain-English meaning |
|---|---|
| **ACL (Access Control List)** | A list saying who may see a specific item, e.g. "Finance-Readers can read this file". |
| **ADR (Architecture Decision Record)** | A short document that records one design decision: the context, the options, the choice, and why. Part IV of this book uses one. |
| **Agent** | An LLM-powered program that can plan steps and call tools (search, APIs, code) to complete a task. |
| **Agentic retrieval** | Letting an LLM plan the search: split a hard question into sub-questions, search for each, and merge results. |
| **ANN (Approximate Nearest Neighbour)** | Fast search that finds *almost* the closest vectors, trading tiny accuracy loss for big speed gains. |
| **BM25** | The classic keyword-scoring formula: rewards documents that contain your rare words, with diminishing returns for repeats. |
| **Brute force (flat / exact) search** | Compare the question with every stored vector. Perfectly accurate, slow at large scale. |
| **BYOC (Bring Your Own Cloud)** | A vendor runs its software inside *your* cloud account, so data stays in your environment. |
| **Chunk / chunking** | A small piece of a document (and the act of cutting documents into pieces) so each can be embedded and searched. |
| **Cosine similarity** | Measures whether two vectors point in the same direction; the most common text-similarity measure. |
| **Cross-encoder** | A model that reads the question and a document together to judge relevance; used for reranking. |
| **Databricks AI Search (formerly Mosaic AI Vector Search)** | Vector, keyword and hybrid search built into the Databricks lakehouse, using tables governed by Unity Catalog. |
| **Dense vector** | A normal embedding, where every slot holds a number. The opposite of a sparse vector. |
| **Dimensions** | How many numbers a vector has (e.g., 1,536). |
| **DiskANN** | A graph-based vector index designed to keep most data on SSD instead of RAM, cutting memory cost at large scale. |
| **DLP (Data Loss Prevention)** | Rules and tools that stop sensitive data from leaving where it should stay. |
| **DSPM (Data Security Posture Management)** | A view or tool that shows where sensitive data lives and who or what can reach it. Microsoft Purview offers a version for AI apps. |
| **Embedding model** | The AI model that turns text, images or other content into embeddings. |
| **Embedding** | A vector created by an AI model that captures the meaning of content. |
| **Entra ID (Microsoft Entra ID)** | Microsoft's identity service (formerly Azure Active Directory) for users, groups and app identities. |
| **ETL (Extract, Transform, Load)** | Pipelines that copy data from sources, reshape it, and load it into another system. |
| **Evals (evaluation)** | Automated tests that score search and answer quality on a fixed set of questions. |
| **Faithfulness / groundedness** | Whether an AI answer only states things supported by the retrieved sources. |
| **Federated query** | Querying many live data sources through one engine without copying the data first. |
| **FinOps** | The practice of tracking, sharing and controlling cloud spending. |
| **Foundry IQ** | Microsoft Foundry's managed knowledge-base feature, built on Azure AI Search, that adds agentic retrieval for agents. |
| **Golden set** | A curated list of realistic questions with known correct documents/answers, used for evals. |
| **GraphRAG** | RAG that uses a knowledge graph (entities and their relationships) to find and summarise information. |
| **HA (High Availability)** | Designing a system so it keeps running when a server or zone fails. |
| **HNSW** | A layered graph index — like motorways, main roads and local streets — that makes vector search fast; usually lives in RAM. |
| **Hybrid search** | Running keyword and vector search together and merging the results. |
| **IaC (Infrastructure as Code)** | Describing your cloud setup in files (for example Bicep or Terraform) so it can be reviewed and repeated. |
| **IVF (Inverted File index)** | Groups vectors into clusters and searches only the nearest clusters. |
| **Knowledge base** | A managed collection of documents prepared for search (chunked, embedded, indexed). |
| **Knowledge graph** | A database of things and the relationships between them. |
| **Lakehouse** | A data platform that mixes a data lake (cheap file storage) with a data warehouse (fast, structured tables). Databricks and Snowflake are examples. |
| **Latency (p50 / p95 / p99)** | Response time for the typical, slow (95th percentile) and very slow (99th percentile) requests. |
| **LLM (Large Language Model)** | An AI model that reads and writes text, such as the models behind chat assistants. |
| **Managed identity** | An Azure identity for an app or service, so it can access resources without stored passwords. |
| **MCP (Model Context Protocol)** | An open standard for connecting AI agents to tools and data — like a USB-C port for AI tools. |
| **Metadata** | Labels stored with each chunk (source, date, tenant, access groups) used for filters, citations and security. |
| **Microsoft Foundry (formerly Azure AI Foundry)** | Microsoft's platform for models, agents, retrieval, evaluation and governance. Renamed from Azure AI Foundry at Ignite in November 2025. |
| **MindsDB / MindsHub** | MindsDB is the open-source federated query engine for AI. MindsHub is the 2026 name of the company's commercial product; the open-source engine continues as a community project. |
| **MRR (Mean Reciprocal Rank)** | How high the first correct result appears, on average (1st = 1, 2nd = 0.5, 3rd = 0.33). |
| **Multi-tenancy** | One system serving many customers (tenants) while keeping their data separate. |
| **nDCG** | A ranking score that rewards putting the most relevant results at the top. |
| **OLTP (Online Transaction Processing)** | The everyday workload of a live app: many small, fast reads and writes (orders, tickets, logins). |
| **Precision@K** | Of the top K results, the share that are actually relevant. |
| **Preview feature** | A feature that is released for testing. It may change, break or be removed, so avoid building critical production systems on it. |
| **Prompt injection** | Hidden instructions in user input or retrieved documents that try to make the AI misbehave. |
| **Purview (Microsoft Purview)** | Microsoft's data governance and security suite: it classifies data, applies sensitivity labels (tags such as "Confidential"), prevents data loss (DLP) and keeps audit records. |
| **Quantization** | Storing vectors with fewer bits (like a smaller JPEG) to save memory, with a small accuracy cost. |
| **RAG (Retrieval-Augmented Generation)** | Find relevant documents first, then let an LLM answer using them — an open-book exam. |
| **RBAC (Role-Based Access Control)** | Granting permissions through roles or groups instead of to each person individually. |
| **Recall / Recall@K** | Of the items that should be found, the share that actually appear (in the top K). |
| **Reranker** | A slower, smarter model that re-orders the top search results for better relevance. |
| **Row-level security (RLS)** | Database rules that limit which rows each user can see. |
| **RRF (Reciprocal Rank Fusion)** | A simple way to merge ranked lists: items high in either list rise; items high in both rise most. |
| **Semantic caching** | Reusing a stored answer when a new question means almost the same as an old one. |
| **Semantic ranker** | Azure AI Search's managed reranking feature (a Microsoft-hosted model that re-orders the top results). |
| **Semantic search** | Search by meaning using embeddings, not just matching words. |
| **Sparse vector** | A vector that is mostly zeros, one slot per word; behaves like smart keyword search. |
| **TCO (Total Cost of Ownership)** | All costs over time: infrastructure, licences, people and operations. |
| **Token** | A small piece of text (roughly three-quarters of an English word) that language and embedding models read and count. |
| **Unity Catalog** | Databricks' central place for data permissions, lineage and discovery. |
| **Vector database** | A database designed to store vectors and search them quickly, with metadata, updates and security. |
| **Vector index** | A data structure (e.g., HNSW, IVF, DiskANN) that speeds up vector search. |
| **Vector** | An ordered list of numbers; in this book, usually an embedding. |

---
[Back to Table of Contents](README.md)

