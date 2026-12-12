# Chapter 9 — Category 4: Federated AI Data Layers, Knowledge Graphs & Lakehouse AI

> **In one sentence:** Not every AI question needs a new copy of your data — sometimes you should **query data where it lives**, **follow relationships**, or **search inside the data platform you already govern**.

## 9.1 Three different ideas in one category

| Idea | Plain-English meaning | Example tools |
|---|---|---|
| **Federated query** | One query engine talks to many live sources (databases, SaaS apps, files) without copying them first. | MindsDB query engine |
| **Knowledge graph / GraphRAG** | Store facts *and the links between them*, then use those links during retrieval. | Neo4j, Microsoft GraphRAG |
| **Lakehouse AI search** | Search built into your analytics platform, reading governed tables directly. (A **lakehouse** is a data platform that mixes a data lake — cheap file storage — with a data warehouse — fast, structured tables.) | Databricks AI Search (formerly Mosaic AI Vector Search), Snowflake Cortex Search, Deep Lake |

## 9.2 Deep dive: MindsDB (commercial product now called MindsHub)

**What it is (plain English):** MindsDB is an open-source **federated query engine for AI**. "Federated" means it asks many systems your question and combines the answers, instead of copying all the data into one place first. You connect it to the systems you already have, such as PostgreSQL, SQL Server, MongoDB, Salesforce, Slack and files. (The project advertises **200+ data sources**.) Then you query all of them with **one SQL dialect** or through an **MCP server**. It also adds **Knowledge Bases** for documents, so you can run semantic, keyword and hybrid search and join the results with live structured data.

**MCP (Model Context Protocol)** is an open standard that lets AI agents call tools and data sources in a consistent way — think of it as a "USB-C port for AI tools". MindsDB's MCP server lets an agent list data sources and run queries across them.

**Verified facts (checked Dec 2026):**
- Knowledge Bases are created with SQL (`CREATE KNOWLEDGE_BASE ...`), with a configurable embedding model, optional reranking model, and a storage backend (e.g., pgvector). Hybrid search can be enabled per query with an `alpha` weight.
- **Naming and product change to watch:** in 2026 the company rebranded its commercial product as **MindsHub**. Public statements say the original open-source **MindsDB query engine continues as a standalone, community-maintained project** (github.com/mindsdb/engine). In this book, **"MindsDB"** means the open-source query engine and **"MindsHub"** means the company's commercial product. Factor this into support and roadmap risk.

**A simple mental model:**

```sql
-- Illustrative only: join live CRM data with semantic search over runbooks
SELECT c.account_name, kb.chunk_content, kb.relevance
FROM my_runbooks_kb AS kb
JOIN crm_db.accounts AS c ON c.product = kb.metadata_product
WHERE kb.content = 'VPN fails after password reset'
  AND c.tier = 'enterprise'
LIMIT 10;
```

*(Syntax simplified for teaching; check the current MindsDB docs for exact column names.)*

![Traditional ETL vs federated query](../assets/images/04-mindsdb-federated-vs-etl.png)

*Figure 9.1 — Copy-everything ETL vs. query-in-place with a federated engine (original illustration).*

| Pros (strengths) | Cons (limitations & watch-outs) |
|---|---|
| Very fast time-to-value: connect existing systems instead of building ETL for each. | Query speed depends on the slowest source; live SaaS APIs have rate limits. |
| Live data — answers reflect what is in the source *now*. | Permissions: the engine connects with service credentials — you must still enforce **per-user** access carefully. |
| One SQL/MCP entry point for agents and apps. | Another layer to secure, monitor and upgrade; governance features differ between open-source and commercial editions. |
| Knowledge Bases bring hybrid search + reranking with little code. | 2026 rebrand → confirm long-term support model before enterprise adoption. |
| Open source, self-hostable (Docker), so data can stay in your network. | Not a replacement for a tuned search engine at large scale. |

- **Operational complexity & cost profile:** Low to start (single Docker container); Medium in production (HA, credentials vault, monitoring). Cost = your hosting + model/API calls + any commercial subscription.
- **Best-fit tier:** ⭐ **Startup / Small SMB** quick wins (unify scattered SaaS + DB data); **Mid-Market** for internal assistants and analytics agents; **Enterprise** for prototypes and departmental use with strong governance around it.
- **When to skip it:** high-QPS customer-facing search, strict per-user document-level security across many sources, or when a governed lakehouse already holds the data.
- **Sources:** [MindsDB Query Engine overview (MindsHub)](https://mindshub.ai/mindsdb-query-engine) · [MindsDB is now MindsHub](https://mindshub.ai/blog/mindsdb-is-now-mindshub) · [mindsdb/engine on GitHub](https://github.com/mindsdb/engine)

## 9.3 Other options in this category

### 9.4 Neo4j (graph database + vector index)

**What it is:** Neo4j is a **graph database**: it stores things (nodes) and their relationships (edges) — e.g., *Customer → owns → Asset → has → Ticket*. It also has native **vector indexes** and full-text indexes. The `neo4j-graphrag` Python package offers retrievers that combine vector and full-text search, then **walk the graph** to pull in related context. (**Cypher** is Neo4j's query language for following links.)

| Pros (strengths) | Cons (limitations & watch-outs) |
|---|---|
| Answers relationship questions that pure similarity cannot ("which customers on firmware 3.2 opened safety tickets?"). | You must design and maintain a graph model (an **ontology** — the agreed list of thing-types and relationship-types) — real effort. |
| Hybrid retrieval: vector + keyword + graph traversal in one place. | Building the graph from unstructured text (entity extraction) costs LLM calls and needs quality checks. |
| Explainable: you can show the path that connected the facts. | Another system to secure and sync. |
| Managed AuraDB on Azure, AWS and GCP; self-hosted Community/Enterprise. | Enterprise features need a commercial licence. |

- **Operational complexity & cost profile:** Medium.
- **Best-fit tier:** **Mid-Market → Enterprise** with richly connected domains (assets, supply chain, fraud, compliance, engineering systems).
- **When to skip it:** Your questions are mostly "find the paragraph that answers X" — hybrid search is enough.
- **Sources:** [Neo4j GraphRAG for Python](https://neo4j.com/docs/neo4j-graphrag-python/current/)

### 9.5 Microsoft GraphRAG (open-source method + library)

**What it is:** **GraphRAG** is an approach (and an open-source library from Microsoft Research). An LLM reads your documents and pulls out **entities** (people, products, places) and the **relationships** between them. It then groups related entities into **communities** and writes a summary for each. **Local search** answers questions about specific entities; **global search** answers big-picture questions ("what are the main themes across all 10,000 incident reports?") that normal RAG struggles with.

**Verified facts (checked Dec 2026):**
- Indexing is expensive: LLM extraction and community summarisation scale with corpus size.
- Microsoft Research also described **LazyGraphRAG** (much cheaper indexing); public sources indicate it is offered through Microsoft products (e.g., Microsoft Discovery) rather than the open-source package — verify current availability.
- Check the GitHub repo's current maintenance status before adopting the library for production.

| Pros (strengths) | Cons (limitations & watch-outs) |
|---|---|
| Unlocks "summarise everything" and theme questions across a whole corpus. | High LLM cost and time to index; re-indexing on change is costly. |
| Produces a reusable knowledge graph as a by-product. | Quality depends on extraction prompts; needs evaluation. |
| Open source; works with Azure OpenAI / Foundry models. | More complex than hybrid RAG; easy to over-engineer. |

- **Operational complexity & cost profile:** Medium–High (batch LLM pipelines + storage + evaluation).
- **Best-fit tier:** **Enterprise** analytics/research use cases; Mid-Market for targeted, high-value corpora.
- **When to skip it:** Most Q&A and support use cases — start with hybrid + rerank and only add GraphRAG for proven global questions.
- **Sources:** [Microsoft GraphRAG](https://github.com/microsoft/graphrag) · [LazyGraphRAG (Microsoft Research)](https://www.microsoft.com/en-us/research/blog/lazygraphrag-setting-a-new-standard-for-quality-and-cost/)

### 9.6 Databricks AI Search (formerly Mosaic AI Vector Search)

**What it is:** Vector, full-text and hybrid search built into the Databricks lakehouse. A **Delta Sync index** stays in sync with a Delta table (Databricks' table format). The table is governed by **Unity Catalog** (Databricks' central place for permissions and data tracking), so permissions and lineage (where the data came from) follow the data.

**Verified facts (checked Dec 2026):**
- Renamed from Mosaic AI Vector Search to **Databricks AI Search** (June 2026, per Databricks). Older blogs and docs still use the old name.
- Storage-optimized endpoints support large indexes; they use triggered (not continuous) sync.

| Pros (strengths) | Cons (limitations & watch-outs) |
|---|---|
| No separate pipeline: index directly from governed lakehouse tables. | Only makes sense if you are on Databricks. |
| Unity Catalog governance and lineage. | Costs follow Databricks compute/endpoint pricing — model carefully. |
| Fits teams already doing data engineering and ML on Databricks (available on Azure Databricks). | Less suited to low-latency, user-facing apps far from the lakehouse. |

- **Operational complexity & cost profile:** Low–Medium for existing Databricks teams.
- **Best-fit tier:** **Mid-Market → Enterprise** data platforms on Databricks.
- **When to skip it:** You are not on Databricks.
- **Sources:** [Databricks AI Search docs](https://docs.databricks.com/aws/en/vector-search/vector-search)

### 9.7 Snowflake Cortex Search

**What it is:** A fully managed **hybrid search service** inside Snowflake (vector + keyword + semantic reranking), generally available since October 2024. You define a search service over a table with SQL; Snowflake handles embedding, indexing and refresh.

| Pros (strengths) | Cons (limitations & watch-outs) |
|---|---|
| SQL-only setup; data never leaves Snowflake's governance boundary. | Snowflake-only; costs follow Snowflake credits. |
| Hybrid + rerank by default. | Less tuning control than self-hosted engines. |
| Works with Snowflake Cortex Agents and RBAC. |  |

- **Operational complexity & cost profile:** Low for Snowflake customers.
- **Best-fit tier:** **Mid-Market → Enterprise** analytics teams on Snowflake.
- **When to skip it:** You are not on Snowflake.
- **Sources:** [Cortex Search overview](https://docs.snowflake.com/en/user-guide/snowflake-cortex/cortex-search/cortex-search-overview)

### 9.8 Deep Lake (Activeloop)

**What it is:** An object-storage-native **multimodal** database for AI (images, video, text, embeddings, tensors). Deep Lake 4.x supports vector, BM25 and hybrid search with its own query language (TQL, the Tensor Query Language), and is often used to stream training data to ML models.

| Pros (strengths) | Cons (limitations & watch-outs) |
|---|---|
| Great for multimodal datasets and ML training workflows. | Niche compared with mainstream databases; smaller community. |
| Cheap object storage; versioning of datasets. | Less suited as a general enterprise RAG backbone. |

- **Operational complexity & cost profile:** Low–Medium.
- **Best-fit tier:** ML-heavy teams in **SMB → Mid-Market**.
- **When to skip it:** Text-only enterprise RAG.
- **Sources:** [Deep Lake docs](https://docs.deeplake.ai/)


## 9.9 How to choose inside this category

```mermaid
flowchart TD
    A["What is the main need?"] --> B{"Data spread across<br/>many live systems?"}
    B -->|Yes| M["Federated query engine<br/>(e.g. MindsDB)"]
    B -->|No| C{"Questions depend on<br/>relationships between things?"}
    C -->|Yes| G["Knowledge graph<br/>(Neo4j or GraphRAG)"]
    C -->|No| D{"Data already governed in<br/>Databricks or Snowflake?"}
    D -->|Yes| L["Lakehouse AI search<br/>(Databricks AI Search or Cortex Search)"]
    D -->|No| H["Go back to Categories 1-3:<br/>hybrid search is probably enough"]
```

*Figure 9.2 — Choosing inside Category 4 (original Mermaid diagram).*

## Takeaways for architects

- **Federation trades copy-and-sync pain for live-query pain.** Great for breadth and freshness; weaker for latency and per-user security.
- **GraphRAG is a specialist tool** — use it when relationship or "whole-corpus" questions are proven, not by default.
- **If your data team lives in a lakehouse, search there first.** Governance comes for free.

---
[Back to Table of Contents](../README.md) · Previous: [Chapter 8](ch08-pure-vector-databases.md) · Next: [Chapter 10 — Cloud AI Platforms & Microsoft Foundry](ch10-cloud-ai-platforms-azure-foundry.md)
