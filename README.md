# Practical AI Search & Data Architecture

### Choosing, Comparing, and Building AI-Ready Databases from SMB to Enterprise

*By Sheshi Sheri · Working draft · Last updated December 2026 (review round 2 complete)*

---

## What this book is

A practical, plain-English guide for engineers and architects who need to **choose, compare and build** the data layer behind AI search and RAG (Retrieval-Augmented Generation) applications.

Most material stops at "pick a vector database". This book goes further:

- It explains the **core ideas simply** (Part I).
- It catalogues **the whole AI data landscape** — operational databases, search engines, pure vector databases, federated/graph/lakehouse layers, and cloud AI platforms like **Microsoft Foundry (formerly Azure AI Foundry)** — with the **same pros/cons template** for every option (Part II).
- It turns that catalogue into **decisions by organisation tier**: Startup/Small SMB, Mid-Market and Enterprise (Part III).
- It ends by **building one real reference application**, chosen with a formal Architecture Decision Record and measured with real numbers (Part IV).

![AI database and data-layer landscape](assets/images/03-ai-database-landscape-map.png)

## Names used in this book

Product names change quickly. This book uses the **current names (December 2026)** and mentions the old name where it helps:

| This book says | Also seen as |
|---|---|
| **Microsoft Foundry** | Azure AI Foundry (renamed Nov 2025) |
| **Foundry IQ** (knowledge bases on **Azure AI Search**) | Azure AI Search "agentic retrieval" |
| **MindsDB** (open-source query engine) / **MindsHub** (commercial product, 2026) | MindsDB (before the 2026 rebrand) |
| **Databricks AI Search** | Mosaic AI Vector Search (before June 2026) |

Features that are still **preview or experimental** are flagged in the text and collected in [Chapter 11, section 11.5](part-3-decision-playbook/ch11-master-comparison-matrix.md#115-preview-and-fast-changing-features-status-as-of-dec-2026).

## How to read this book

- **New to AI search?** Read Part I in order — every technical term is explained in one plain sentence before going deeper.
- **Choosing a technology?** Jump to the [Master Comparison Matrix](part-3-decision-playbook/ch11-master-comparison-matrix.md), shortlist 2–3 options, then read their Part II sections.
- **Planning for your company size?** Go straight to the [Playbooks by Tier](part-3-decision-playbook/ch12-playbook-smb-midmarket-enterprise.md).
- **Tempted to add a vector database?** Read [When NOT to Use a Vector Database](part-3-decision-playbook/ch13-when-not-to-use-a-vector-database.md) first.
- **Stuck on a word?** See the [Glossary](glossary.md).

## Table of Contents

### Part I — Simple Foundations
1. [Why Traditional Search Breaks in the AI Era](part-1-foundations/ch01-why-traditional-search-breaks.md)
2. [Embeddings, Vectors and Similarity Made Simple](part-1-foundations/ch02-embeddings-vectors-made-simple.md)
3. [How Vector Indexes Work (Without the Heavy Math)](part-1-foundations/ch03-vector-indexes-without-heavy-math.md)
4. [Hybrid Search, Metadata Filtering and Reranking](part-1-foundations/ch04-hybrid-search-filtering-reranking.md)
5. [Measuring Quality First (Evals, Latency and Cost)](part-1-foundations/ch05-measuring-quality-evals-latency-cost.md)

### Part II — The Database & AI Data Options Catalog
6. [Category 1: Operational Databases with Vector Support](part-2-options-catalog/ch06-operational-databases-with-vector.md) — PostgreSQL + pgvector/pgvectorscale, SQL Server 2025 / Azure SQL, MongoDB Atlas, Redis, YugabyteDB, DuckDB, LanceDB, sqlite-vec
7. [Category 2: Search-First & Hybrid Engines](part-2-options-catalog/ch07-search-first-hybrid-engines.md) — Azure AI Search (Foundry IQ), Elasticsearch, OpenSearch, Typesense
8. [Category 3: Purpose-Built Vector Databases](part-2-options-catalog/ch08-pure-vector-databases.md) — Qdrant, Milvus/Zilliz, Weaviate, Pinecone, Chroma, Vespa, turbopuffer, FAISS
9. [Category 4: Federated AI Data Layers, Knowledge Graphs & Lakehouse AI](part-2-options-catalog/ch09-federated-ai-data-layers-and-graphrag.md) — MindsDB / MindsHub, Neo4j, Microsoft GraphRAG, Databricks AI Search (formerly Mosaic AI Vector Search), Snowflake Cortex Search, Deep Lake
10. [Category 5: Cloud AI Platforms & Microsoft Foundry](part-2-options-catalog/ch10-cloud-ai-platforms-azure-foundry.md) — Microsoft Foundry (formerly Azure AI Foundry) deep dive + Amazon Bedrock and Google Vertex AI comparison

### Part III — Decision Playbook
11. [Master Comparison Matrix & Decision Flowchart](part-3-decision-playbook/ch11-master-comparison-matrix.md)
12. [Playbooks: Startup/SMB, Mid-Market and Enterprise](part-3-decision-playbook/ch12-playbook-smb-midmarket-enterprise.md)
13. [When NOT to Use a Vector Database](part-3-decision-playbook/ch13-when-not-to-use-a-vector-database.md)

### Part IV — Architecture Assessment & Building the Final Application
- [Part IV overview & scaffold](part-4-application-build/README.md)
  - 14. Our Architecture Decision Record (ADR) *(planned)*
  - 15. App Build Step 1: Data Ingestion, Chunking & Metadata Pipeline *(planned)*
  - 16. App Build Step 2: Hybrid Search, Filtering & Retrieval Evaluation *(planned)*
  - 17. App Build Step 3: Security, Access Control & Guardrails *(planned)*
  - 18. App Build Step 4: Cloud Deployment, Monitoring & Operations *(planned)*

### Back matter
- [Glossary](glossary.md)
- [Research sources (Dec 2026)](research/sources-2026-12.md)

## Status tracker

| Part | Status | Notes |
|---|---|---|
| Part I — Foundations | ✅ Complete (draft v2) | Review round 2 done: plain-English polish, Mermaid fixes |
| Part II — Options Catalog | ✅ Complete (draft v2) | Facts checked against vendor docs, Dec 2026; preview features flagged |
| Part III — Decision Playbook | ✅ Complete (draft v2) | Ratings are illustrative assessments, not benchmarks; validate in Part IV |
| Part IV — Application Build | 🟡 Ready for ADR & App Build | Waiting on stack selection |
| Glossary | ✅ Complete | 68 terms |

## Figures (all original)

| # | Figure | Used in |
|---|---|---|
| 1 | [Keyword vs semantic vs hybrid search](assets/images/01-keyword-vs-semantic-hybrid.png) | Chapter 1 |
| 2 | [Vector index trade-offs](assets/images/02-vector-index-tradeoffs.png) | Chapter 3 |
| 3 | [AI database landscape map](assets/images/03-ai-database-landscape-map.png) | README, Chapter 6 |
| 4 | [Traditional ETL vs federated query (MindsDB)](assets/images/04-mindsdb-federated-vs-etl.png) | Chapter 9 |
| 5 | [Microsoft Foundry (formerly Azure AI Foundry) retrieval & security](assets/images/05-microsoft-foundry-architecture.png) | Chapter 10 |
| 6 | [Stacks by organisation tier](assets/images/06-smb-midmarket-enterprise-tiers.png) | Chapter 12 |

All PNG figures are generated from code in [`scripts/generate_diagrams.py`](scripts/generate_diagrams.py) (`pip install matplotlib`, then `python scripts/generate_diagrams.py`). Flow diagrams inside chapters use GitHub-native Mermaid (labels are quoted so they render cleanly).

## Writing principles

1. **Plain English.** Every technical term gets a one-sentence explanation with an everyday example.
2. **100% original.** All prose, tables, examples and diagrams are written from scratch. No copied text or images; vendor names are used only to identify products.
3. **No invented numbers.** Capability facts link to sources checked in December 2026. Any size, latency or cost ranges are clearly marked as **illustrative planning estimates**. Real benchmark numbers will come only from our own measurements in Part IV.
4. **Same template for every option:** what it is, pros, cons, ops & cost profile, best-fit tier, when to skip it.

## Copyright

© 2026 Sheshi Sheri. All rights reserved. Product names and trademarks belong to their respective owners.
