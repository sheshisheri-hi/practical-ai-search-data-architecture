# Chapter 8 — Category 3: Purpose-Built Vector Databases

> **In one sentence:** Pure vector databases put vector search first — they shine at large scale, heavy filtering and many tenants, but they are one more system to secure and keep in sync.

## When does a dedicated vector database make sense?

Consider this category when **at least one** of these is true (and you measured it):

- Your operational database cannot meet **p95 latency** or **recall** targets at your scale.
- Vector workloads **hurt** your transactional database.
- You need **advanced vector features**: multi-vector, sparse + dense hybrid, GPU indexes, tiered storage, per-tenant isolation at large scale.
- You have **100M+ vectors** and RAM cost is a problem.

The cost: **data duplication**. Your source of truth stays somewhere else, so you need a reliable sync pipeline, and you must copy permissions too.

## The options

### 8.1 Qdrant

**What it is:** An open-source (Apache 2.0) vector database written in Rust. It stores vectors with a JSON **payload** (metadata) and is known for strong **filtered search**, **hybrid search** that mixes *dense* vectors (normal embeddings) with *sparse* vectors (keyword-style), merged with RRF or DBSF (distribution-based score fusion — a score-based way to merge lists), plus several quantization options.

**Verified facts (checked Dec 2026):**
- Supports payload-based multitenancy for many small tenants and **tiered multitenancy** (dedicated shards for large tenants with promotion).
- Quantization options include scalar and binary (vendor cites up to 32× memory reduction).
- Delivery: self-hosted, Qdrant Cloud (managed, incl. Azure), Hybrid Cloud (your Kubernetes), and Private Cloud.

| Pros (strengths) | Cons (limitations & watch-outs) |
|---|---|
| Excellent filtering and multi-tenancy design. | Another system to secure, back up and keep in sync with your source data. |
| Simple to run (single binary / container) yet scales to distributed clusters. | Self-hosted access control uses API keys or JWTs (signed login tokens) — enterprise single sign-on features are mostly in the cloud tiers. |
| Native sparse vectors → real hybrid search in one engine. | Not a full search engine (fewer text-analysis features than Elastic). |
| Fast, memory-efficient Rust core; good docs. |  |
| Can run in your own Kubernetes for data control. |  |

- **Operational complexity & cost profile:** Low–Medium. Self-hosted cost = your nodes; managed priced by cluster resources.
- **Best-fit tier:** ⭐ **Mid-Market default** for pure vector; SMB friendly; Enterprise via Hybrid/Private Cloud.
- **When to skip it:** Your corpus fits comfortably in Postgres, or you need deep keyword relevance tuning.
- **Sources:** [Qdrant hybrid queries](https://qdrant.tech/documentation/concepts/hybrid-queries/) · [Qdrant multitenancy](https://qdrant.tech/documentation/guides/multiple-partitions/)

### 8.2 Milvus / Zilliz Cloud

**What it is:** **Milvus** is an open-source (Apache 2.0, LF AI & Data) vector database designed for very large scale, with separate compute and storage tiers and many index types (HNSW, IVF, DiskANN, GPU indexes). **Zilliz Cloud** is the managed service from the Milvus creators.

**Verified facts (checked Dec 2026):**
- Milvus 2.6 added **RaBitQ** (a 1-bit compression method, similar to binary quantization in Chapter 3) and **tiered storage** (hot data in memory/SSD, cold data in object storage).
- Deployment modes: Milvus Lite (embedded), Standalone, Distributed (Kubernetes).

| Pros (strengths) | Cons (limitations & watch-outs) |
|---|---|
| Built for billions of vectors; many index and GPU options. | Distributed Milvus has many components (etcd, object storage, message queue) — real Kubernetes skills needed. |
| Cloud-native architecture: scale query, data and index nodes separately. | Overkill below tens of millions of vectors. |
| Hybrid search with sparse + dense vectors, multi-vector, partition keys for multi-tenancy. | Tuning choices can overwhelm small teams. |
| Managed option (Zilliz Cloud) on major clouds including Azure. |  |

- **Operational complexity & cost profile:** High self-managed (distributed); Low–Medium on Zilliz Cloud.
- **Best-fit tier:** **Enterprise** and large **Mid-Market** with 100M+ vectors.
- **When to skip it:** Small/medium corpora, or no platform team for Kubernetes operations.
- **Sources:** [Milvus docs](https://milvus.io/docs) · [Milvus 2.6 release notes](https://milvus.io/docs/release_notes.md)

### 8.3 Weaviate

**What it is:** An open-source vector database (BSD-3-Clause) written in Go, with built-in **hybrid search** (BM25/BM25F + vectors with an `alpha` weight), **vectorizer modules** that call embedding models for you, generative (RAG) modules, and native **multi-tenancy**.

| Pros (strengths) | Cons (limitations & watch-outs) |
|---|---|
| Developer-friendly: auto-vectorization, GraphQL/REST/gRPC APIs, good client libraries. | HNSW memory costs at scale (mitigate with quantization). |
| Built-in hybrid search and multi-tenancy (each tenant isolated in its own shard). | Module-based model calls add hidden dependencies and cost. |
| Self-hosted, Weaviate Cloud (serverless/dedicated), or BYOC options. | Some isolation/enterprise features are in paid editions. |
| Active community and many integrations. |  |

- **Operational complexity & cost profile:** Low–Medium.
- **Best-fit tier:** **SMB → Mid-Market**, especially SaaS with many tenants.
- **When to skip it:** You need strict on-prem enterprise governance without paid editions, or your data already lives well in a search engine.
- **Sources:** [Weaviate hybrid search](https://docs.weaviate.io/weaviate/search/hybrid)

### 8.4 Pinecone

**What it is:** A proprietary, fully managed vector database. Its **serverless** architecture separates storage (object storage) from compute, so you pay for usage rather than fixed nodes. It also offers **integrated inference** (embedding and reranking models behind the same API).

**Verified facts (checked Dec 2026):**
- **Dedicated read nodes** (reserved servers for steady, high query-per-second (QPS) reads) were introduced in public preview (Dec 2025) — confirm current status.
- **BYOC** ("bring your own cloud") runs the data part of the service inside your own cloud account (vendor docs list AWS/GCP, with Azure noted in some sources — confirm for your region).
- Hosted rerank models are available via integrated inference.

| Pros (strengths) | Cons (limitations & watch-outs) |
|---|---|
| Zero infrastructure to operate; fast to production. | Closed source; no self-hosting except BYOC. |
| Usage-based pricing is friendly for spiky or small workloads. | Costs can rise with heavy, steady query volume — model it. |
| Namespaces (separate sections of one index) for simple multi-tenancy. | Data leaves your cloud unless you use BYOC/private networking. |
| Integrated embed + rerank reduces moving parts. | Fewer relational/keyword features than databases or search engines. |

- **Operational complexity & cost profile:** Very low operations; cost is usage-based (reads, writes, storage).
- **Best-fit tier:** **Startup → Mid-Market** wanting speed over control; Enterprise with BYOC/private networking.
- **When to skip it:** Strict data-residency or on-prem rules, or a steady high-QPS workload where self-hosting is clearly cheaper.
- **Sources:** [Pinecone docs](https://docs.pinecone.io/)

### 8.5 Chroma

**What it is:** An open-source (Apache 2.0) vector database that started as the easiest way to add retrieval to a Python notebook. Chroma Cloud (launched 2025) runs **Chroma Distributed**, a Rust-based, object-storage-native version of the same open-source system.

| Pros (strengths) | Cons (limitations & watch-outs) |
|---|---|
| Easiest getting-started experience; huge use in tutorials and prototypes. | Fewer enterprise features (fine-grained RBAC, compliance) than mature platforms. |
| Same open-source engine local and in the cloud. | Self-hosted distributed mode is newer — validate operations carefully. |
| Supports metadata filters and full-text/regex search. |  |

- **Operational complexity & cost profile:** Very low locally; Low on Chroma Cloud.
- **Best-fit tier:** **Startup / SMB** and prototyping in every tier.
- **When to skip it:** Regulated enterprise production without a clear security and support story.
- **Sources:** [Chroma docs](https://docs.trychroma.com/)

### 8.6 Vespa

**What it is:** An open-source (Apache 2.0) search and serving engine that originated at Yahoo. It combines keyword search, vector search, structured filtering and **machine-learned ranking** in one distributed system that scales to billions of documents. It can run ML models in the common ONNX format and supports multi-vector (late-interaction) ranking (see Chapter 2).

| Pros (strengths) | Cons (limitations & watch-outs) |
|---|---|
| Most powerful ranking flexibility in this book: custom rank profiles mixing BM25, vector closeness and ML models. | Steep learning curve (schemas, rank profiles, application packages). |
| Proven at very large scale with real-time updates. | Smaller talent pool. |
| Self-hosted or Vespa Cloud. | Heavy for simple RAG. |

- **Operational complexity & cost profile:** High self-managed; Medium on Vespa Cloud.
- **Best-fit tier:** **Enterprise** search/recommendation teams with ML ranking skills.
- **When to skip it:** Most RAG projects where hybrid + an off-the-shelf reranker is enough.
- **Sources:** [Vespa docs](https://docs.vespa.ai/)

### 8.7 turbopuffer

**What it is:** A managed, **object-storage-native** search engine: object storage (like S3) is the durable source of truth, and stateless query nodes cache hot data on SSD and in memory. It supports vector and full-text search and is designed for very large, many-namespace workloads at low storage cost.

**Verified facts (checked Dec 2026):**
- Writes go to a write-ahead log (a durable journal of changes) and are indexed in the background; data that is not yet indexed is still searchable by scanning it exhaustively.
- Uses a cluster-centre-based ANN index (SPFresh-style, which allows the index to be updated without full rebuilds) designed to minimise slow trips to object storage.

| Pros (strengths) | Cons (limitations & watch-outs) |
|---|---|
| Very low storage cost per vector (object storage pricing). | **Cold** queries (data not cached) are slower than RAM-based systems. |
| Scales to huge numbers of namespaces (e.g., one per customer). | Proprietary, managed-only; newer vendor. |
| No infrastructure to run. | Fewer enterprise integrations today. |

- **Operational complexity & cost profile:** Very low operations; usage-based cost.
- **Best-fit tier:** **Mid-Market** SaaS with many tenants and large, mostly-cold data.
- **When to skip it:** You need consistently single-digit-millisecond latency on every query, or strict self-hosting.
- **Sources:** [turbopuffer architecture](https://turbopuffer.com/docs/architecture)

### 8.8 FAISS (a library, not a database)

**What it is:** **FAISS** (from Meta) is a C++/Python **library** of vector index algorithms (flat, IVF, PQ, HNSW, GPU indexes — now with NVIDIA cuVS integration). Many databases use FAISS-like ideas or FAISS itself inside. But FAISS alone does not give you storage, durability, replication, metadata filtering at scale, access control, or an API server.

| Pros (strengths) | Cons (limitations & watch-outs) |
|---|---|
| Fastest way to experiment with index types and quantization. | You must build everything a database provides: persistence, updates, filtering, security, HA. |
| Excellent GPU support for building and searching very large indexes offline. | Not a service — easy to end up with a fragile home-made database. |
| Free and battle-tested. |  |

- **Operational complexity & cost profile:** Low to start, **high to productionize**.
- **Best-fit tier:** Research, benchmarking and offline batch jobs in any tier.
- **When to skip it:** As the backbone of a production, multi-user retrieval service.
- **Sources:** [FAISS on GitHub](https://github.com/facebookresearch/faiss)


## 8.9 Category summary

| Option | Licence | Self-host | Managed | Sweet spot (illustrative) | Best tier |
|---|---|---|---|---|---|
| Qdrant | Apache 2.0 | Yes | Qdrant Cloud / Hybrid Cloud | 1M → 1B+ with filtering | Mid-Market |
| Milvus / Zilliz | Apache 2.0 | Yes (K8s) | Zilliz Cloud | 100M → billions | Enterprise |
| Weaviate | BSD-3 | Yes | Weaviate Cloud | Multi-tenant SaaS | SMB → Mid-Market |
| Pinecone | Proprietary | BYOC only | Yes | Fast start, spiky load | Startup → Mid-Market |
| Chroma | Apache 2.0 | Yes | Chroma Cloud | Prototypes, small apps | Startup / SMB |
| Vespa | Apache 2.0 | Yes | Vespa Cloud | Complex ranking at scale | Enterprise |
| turbopuffer | Proprietary | No | Yes | Huge, mostly-cold, many namespaces | Mid-Market SaaS |
| FAISS | MIT | Library | — | Benchmarks, offline | Research |

## Takeaways for architects

- **A dedicated vector DB is a scaling decision, not a starting decision** for most teams.
- **Plan the sync and permission-copy pipeline** before you pick the product; that is where incidents happen.
- **Prefer open-source engines with a managed option** (Qdrant, Milvus, Weaviate) if portability and exit strategy matter.

---
[Back to Table of Contents](../README.md) · Previous: [Chapter 7](ch07-search-first-hybrid-engines.md) · Next: [Chapter 9 — Federated AI Data Layers & GraphRAG](ch09-federated-ai-data-layers-and-graphrag.md)
