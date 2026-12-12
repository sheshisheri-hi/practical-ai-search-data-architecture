# Chapter 7 — Category 2: Search-First & Hybrid Engines

> **In one sentence:** Search engines were built for ranking text; they added vectors — so they are often the strongest choice when you need *excellent hybrid search* rather than *only* vectors.

## Why consider a search engine?

Search engines have decades of features that pure vector stores are still catching up on: language analysers (stemming, synonyms, stop words), BM25, facets, highlighting, typo tolerance, and relevance tuning. Now they also store vectors, so they can do **keyword + vector + reranking in one engine**.

**Choose this category when:** keyword precision matters (codes, names, legal text), you need facets/filters for a UI, or you want a managed hybrid + rerank pipeline with little custom code.

## The options

### 7.1 Azure AI Search (also the engine behind Foundry IQ)

**What it is:** Microsoft's fully managed search service. It combines keyword (BM25) search, vector search (HNSW or exhaustive KNN), **hybrid search merged with RRF**, and an optional **semantic ranker** (a Microsoft-hosted reranking model). Built-in **indexers** pull data from Blob storage, SharePoint, Azure SQL, Cosmos DB and more, and **integrated vectorization** can chunk and embed content during indexing. In Microsoft Foundry, Azure AI Search powers **Foundry IQ knowledge bases**, which add **agentic retrieval** (LLM query planning, parallel sub-queries, citations).

**Verified facts (checked Dec 2026):**
- Hybrid queries run keyword and vector searches, merge with RRF, and the semantic ranker can rerank the top ~50 merged results.
- Document-level access control (ACLs — per-document lists of who may read): permission data from sources such as SharePoint, ADLS Gen2 and Blob storage, or pushed by your own code, is stored with each document as Microsoft Entra user/group IDs and checked against the caller's token. These permission features are **generally available** in REST API `2026-10-01`. **Purview sensitivity label** enforcement and OneLake source permissions are still **preview** (as of Dec 2026).
- Vector storage quotas are per partition and per tier (e.g., Basic 5 GB, S1 35 GB, S2 150 GB, S3 300 GB, L1 150 GB, L2 300 GB per Microsoft Learn at time of checking).

| Pros (strengths) | Cons (limitations & watch-outs) |
|---|---|
| Best-integrated retrieval for Azure: Entra ID, private endpoints, managed identity, Purview, Foundry agents. | Azure-only; you pay per search unit (storage partitions × copies, called replicas) whether busy or idle. |
| Hybrid + semantic ranker out of the box — strong quality with little tuning. | Vector quota per partition can force you into higher tiers for large corpora — plan with quantization and narrower dimensions. |
| Indexers and integrated vectorization reduce custom ingestion code. | Semantic ranker and agentic retrieval add per-query cost and latency. |
| Fully managed: no clusters to patch. | Less low-level control than self-hosted engines; some features (e.g., Purview label enforcement) are still preview as of Dec 2026. |
| Agentic retrieval via Foundry IQ for complex questions. |  |

- **Operational complexity & cost profile:** Low (managed). Cost = tier × partitions × replicas + semantic ranker / agentic retrieval usage. Illustrative: small production apps often start on Basic/S1.
- **Best-fit tier:** ⭐ **Mid-Market & Enterprise default on Azure**; SMBs on Azure who want managed hybrid search.
- **When to skip it:** You are not on Azure, need on-prem, or your corpus is tiny and already fits well in Postgres.
- **Sources:** [Hybrid search overview](https://learn.microsoft.com/en-us/azure/search/hybrid-search-overview) · [What is Foundry IQ?](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/what-is-foundry-iq) · [Service limits](https://learn.microsoft.com/en-us/azure/search/search-limits-quotas-capacity)

### 7.2 Elasticsearch (Elastic)

**What it is:** The best-known search engine with open-source roots. It is built on Apache Lucene, a widely used open-source search library. It supports BM25 and dense vectors (HNSW). It also offers:
- **BBQ (Better Binary Quantization)** — strong vector compression (see Chapter 3 on quantization).
- **`semantic_text`** — a field type that chunks and embeds your text for you.
- **ELSER** — Elastic's own learned *sparse* model (a smarter keyword-style search).
- **Retrievers** — building blocks for hybrid search and reranking.

**Verified facts (checked Dec 2026):**
- `semantic_text` with `bbq_hnsw` index options gives large vector compression (vendor docs cite up to ~32×).
- Elasticsearch is available under AGPL (a strict open-source licence) as one option, but some advanced features (for example certain hybrid **retrievers such as RRF**) require a paid subscription tier — check the current Elastic subscription matrix.

| Pros (strengths) | Cons (limitations & watch-outs) |
|---|---|
| Mature, battle-tested at huge scale; rich text analysis, aggregations and facets. | Cluster tuning (shards, memory settings for the Java runtime) needs real skill. |
| Strong logging/observability ecosystem (many teams already run it). | Licensing is nuanced; key features may sit behind paid tiers. |
| Managed on Elastic Cloud (Azure, AWS, GCP) or self-managed. | RAM-heavy for large vector workloads unless you use quantization. |
| Lots of AI features: semantic_text, ELSER, inference endpoints, reranking. | Can be expensive at scale. |

- **Operational complexity & cost profile:** Medium–High self-managed; Medium on Elastic Cloud.
- **Best-fit tier:** **Mid-Market & Enterprise**, especially if Elastic is already in your estate.
- **When to skip it:** You have no search/Elastic skills and a small corpus — Postgres or a managed service is simpler.
- **Sources:** [Elastic semantic_text](https://www.elastic.co/docs/reference/elasticsearch/mapping-reference/semantic-text) · [Elastic subscriptions](https://www.elastic.co/subscriptions)

### 7.3 OpenSearch

**What it is:** An open-source search and analytics engine (Apache 2.0), forked from Elasticsearch and now governed by the **OpenSearch Software Foundation** under the Linux Foundation. Its vector engine supports Lucene HNSW and **Faiss** (HNSW, IVF, quantization), plus neural search and hybrid queries with score normalisation or RRF.

| Pros (strengths) | Cons (limitations & watch-outs) |
|---|---|
| Truly open-source licence with community governance. | Same operational complexity class as Elasticsearch. |
| Managed as **Amazon OpenSearch Service** (including Serverless) — also a vector store option for Amazon Bedrock Knowledge Bases. | Feature set diverges from Elasticsearch over time; check plugin support. |
| Faiss engine gives many index and compression choices for large scale. | Managed offering is strongest on AWS. |
| Hybrid search, neural plugins, and ML connectors to external models. |  |

- **Operational complexity & cost profile:** Medium–High self-managed; Low–Medium on Amazon OpenSearch Serverless.
- **Best-fit tier:** **Mid-Market & Enterprise**, especially on AWS or where Apache 2.0 matters.
- **When to skip it:** You are Azure-first and want a native managed service (use Azure AI Search), or you are small and on Postgres.
- **Sources:** [OpenSearch vector search](https://docs.opensearch.org/latest/vector-search/)

### 7.4 Typesense

**What it is:** A lightweight, open-source search engine (GPL-3.0) focused on fast, typo-tolerant, developer-friendly search. It supports vector fields, **built-in embedding models** (it can embed your text automatically), and hybrid search that blends keyword and semantic rank (an `alpha` setting controls the mix).

| Pros (strengths) | Cons (limitations & watch-outs) |
|---|---|
| Very easy to run and use — great developer experience. | Holds indexes in memory — watch RAM at larger scale. |
| Built-in embeddings mean less pipeline code. | Fewer enterprise security and governance features than Azure AI Search or Elastic. |
| Fast for site/app/product search with typo tolerance and facets. | Smaller ecosystem for complex RAG pipelines. |
| Typesense Cloud managed option. |  |

- **Operational complexity & cost profile:** Low.
- **Best-fit tier:** **Startup / SMB** and product-search use cases in Mid-Market.
- **When to skip it:** Large, regulated, document-level-ACL enterprise RAG.
- **Sources:** [Typesense vector search](https://typesense.org/docs/guide/semantic-search.html)


## 7.5 Category summary

| Option | Licence / delivery | Hybrid + rerank | Security integration | Best tier |
|---|---|---|---|---|
| Azure AI Search | Managed (Azure) | Yes: RRF + semantic ranker; agentic retrieval via Foundry IQ | Entra ID, private endpoints, doc-level ACL (GA), Purview labels (preview, Dec 2026) | Mid-Market → Enterprise on Azure |
| Elasticsearch | AGPL / Elastic licence + paid tiers; Elastic Cloud | Yes (some features paid) | Mature RBAC, document/field-level security (paid tiers) | Mid-Market → Enterprise |
| OpenSearch | Apache 2.0; AWS managed | Yes | Security plugin, fine-grained access control | Mid-Market → Enterprise (AWS) |
| Typesense | GPL-3.0; Typesense Cloud | Yes (alpha blend) | API keys with scoped filters | SMB |

## Takeaways for architects

- On **Azure**, Azure AI Search is the most direct path to secure, managed hybrid retrieval with agent integration.
- **Elastic/OpenSearch** make sense when you already run them or need full control and portability.
- **Document-level security** is the deciding feature for enterprise RAG — test it with your identity model before choosing.

---
[Back to Table of Contents](../README.md) · Previous: [Chapter 6](ch06-operational-databases-with-vector.md) · Next: [Chapter 8 — Purpose-Built Vector Databases](ch08-pure-vector-databases.md)
