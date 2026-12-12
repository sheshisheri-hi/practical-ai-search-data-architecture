# Chapter 6 — Category 1: Operational Databases with Vector Support

> **In one sentence:** The cheapest vector database is often the database you already run — add vectors to it before buying something new.

## How to read Part II

Every technology in Part II uses the same template so you can compare them fairly:

1. **What it is** — in plain English
2. **Pros** and **Cons**
3. **Operational complexity & cost profile**
4. **Best-fit tier** — Startup / Small SMB, Mid-Market, or Enterprise
5. **When to skip it**

> **About facts and prices:** capability facts were checked against vendor documentation and announcements in **December 2026** (links in each section). Products change fast — re-check before you commit. Any size or cost ranges are **illustrative planning estimates**, not quotes or benchmarks.

![AI database landscape map](../assets/images/03-ai-database-landscape-map.png)

*Figure 6.1 — The five categories covered in Part II (original illustration).*

## Why "operational databases" first?

An **operational database** is the database your applications already read and write every day (orders, customers, tickets). It handles **OLTP** — many small, fast reads and writes from a live app. Adding vector search *inside* it gives you:

- **One copy of the data** — no sync pipeline to break.
- **One security model** — the same users, roles and row-level rules.
- **Transactions** — a document and its embedding update together.
- **One bill and one on-call rotation.**

The trade-off: general-purpose databases are rarely the *fastest* or *most feature-rich* search engines at very large scale. For most teams under tens of millions of chunks, that trade-off is worth it.

## The options

### 6.1 PostgreSQL + pgvector / pgvectorscale

**What it is:** PostgreSQL is the popular open-source relational database. **pgvector** is an extension that adds a `vector` column type, distance operators and ANN indexes (HNSW and IVFFlat). **pgvectorscale** (from Timescale / Tiger Data) adds a **StreamingDiskANN** index and statistical binary quantization on top of pgvector.

**Verified facts (checked Dec 2026):**
- pgvector 0.8 added **iterative index scans** (`hnsw.iterative_scan`) so filtered queries keep scanning until enough rows match.
- HNSW indexes support `vector` up to 2,000 dimensions, `halfvec` (16-bit) up to 4,000, and `bit` up to 64,000 — so 3,072-dim models are usually indexed as `halfvec` or with binary quantization + rescoring.
- Azure Database for PostgreSQL Flexible Server offers `vector`, **`pg_diskann`** and the **`azure_ai`** extension (call Azure OpenAI / Foundry embedding models from SQL).

| Pros (strengths) | Cons (limitations & watch-outs) |
|---|---|
| Vectors live next to your business data: one transaction, one backup, real SQL joins. | Large HNSW indexes need lots of RAM; index builds on tens of millions of rows take time and memory. |
| Hybrid search with built-in full-text search (`tsvector`) plus vectors in one query. | Built-in full-text ranking is not true BM25 (extensions such as ParadeDB's `pg_search` or VectorChord's BM25 help). |
| Row-level security (RLS) can enforce tenant and user permissions in the database itself. | Scaling past one big node needs sharding (Citus) or a distributed Postgres-compatible DB. |
| Huge ecosystem and every cloud has a managed option (Azure, AWS, GCP, Supabase, Neon, Tiger Data). | Vector workloads can compete with transactional workloads for CPU and cache — consider a read replica. |
| Free and open source; skills already exist in most teams. |  |

- **Operational complexity & cost profile:** Low if you already run Postgres. Cost = your existing database tier plus extra RAM/storage. Illustrative: comfortable from thousands up to tens of millions of vectors per node with tuning.
- **Best-fit tier:** ⭐ **Startup / Small SMB default**; strong for **Mid-Market**; Enterprise for app-scoped RAG.
- **When to skip it:** You need hundreds of millions of vectors with tight latency, heavy multi-tenant vector traffic separate from OLTP, or advanced search features (faceting, learned ranking) out of the box.
- **Sources:** [pgvector 0.8.0 release](https://www.postgresql.org/about/news/pgvector-080-released-2952/) · [pgvectorscale README](https://github.com/timescale/pgvectorscale/blob/main/README.md) · [Azure PostgreSQL DiskANN](https://learn.microsoft.com/en-us/azure/postgresql/extensions/how-to-use-pgdiskann)

### 6.2 SQL Server 2025 / Azure SQL (native VECTOR type)

**What it is:** Microsoft's relational database now has a native **`VECTOR`** data type and functions such as `VECTOR_DISTANCE`, plus a **DiskANN-based vector index** (`CREATE VECTOR INDEX`) and `VECTOR_SEARCH` for approximate search.

**Verified facts (checked Dec 2026 against Microsoft Learn):**
- In **SQL Server 2025** the `VECTOR` type and vector functions are generally available (GA), but `CREATE VECTOR INDEX` / `VECTOR_SEARCH` (the DiskANN index) is still a **preview** feature that needs `PREVIEW_FEATURES = ON`. Preview features can change and are not recommended as the foundation of a regulated production system.
- The vector index and `VECTOR_SEARCH` are **GA in Azure SQL Database, SQL database in Fabric, and Azure SQL Managed Instance** on the *Always-up-to-date* update policy. Managed Instance on the *SQL Server 2025* update policy follows the preview status of SQL Server 2025.
- **Rule of thumb:** for production ANN search today, Azure SQL Database is the safer Microsoft choice; on-premises SQL Server 2025 should use exact search (or accept preview risk).

| Pros (strengths) | Cons (limitations & watch-outs) |
|---|---|
| Natural choice for .NET / Microsoft shops: T-SQL, existing backups, **HA** (high availability — keeps running if a server fails), auditing, **Always Encrypted** (encrypts sensitive columns so even admins cannot read them), and Microsoft Entra ID sign-in. | The approximate vector index on SQL Server 2025 is still **preview** (Dec 2026) — use exact search or wait for GA for production on-prem. It is GA in Azure SQL Database. |
| Join vectors with relational data in one query; no extra system to secure. | Full-text + vector hybrid ranking needs more hand-written SQL than in dedicated search engines. |
| DiskANN keeps memory needs lower than RAM-only graph indexes. | Licensing cost (per-core) can be significant at scale. |
| Works on-premises (SQL Server 2025) and in Azure — helpful for hybrid and regulated estates. | Smaller vector-search community and fewer examples than Postgres. |

- **Operational complexity & cost profile:** Low for teams already running SQL Server / Azure SQL. Cost follows your existing SQL licence or vCore/DTU tier.
- **Best-fit tier:** **Mid-Market** and **Enterprise** Microsoft estates; SMBs already on Azure SQL. (Production ANN: Azure SQL GA; SQL Server 2025 preview — Dec 2026.)
- **When to skip it:** You are not a SQL Server shop, need preview-free on-prem ANN today, or need search-engine features (facets, BM25 tuning, semantic ranker).
- **Sources:** [CREATE VECTOR INDEX (Microsoft Learn)](https://learn.microsoft.com/en-us/sql/t-sql/statements/create-vector-index-transact-sql?view=sql-server-ver17) · [Vector search in SQL Server](https://learn.microsoft.com/en-us/sql/sql-server/ai/vectors?view=sql-server-ver17) · [DiskANN GA in Azure SQL](https://devblogs.microsoft.com/azure-sql/diskann-vector-index-search-are-now-generally-available-in-azure-sql/)

### 6.3 MongoDB Atlas Vector Search

**What it is:** MongoDB is a document (JSON-style) database. **Atlas Vector Search** lets you store embeddings inside your documents and search them with the `$vectorSearch` step of a MongoDB query pipeline. It sits alongside Atlas Search, the full-text feature built on Lucene (a popular open-source search library).

**Verified facts (checked Dec 2026):**
- Since September 2025, **MongoDB Community Edition** includes vector search in **public preview** for self-managed dev/test (via the separate `mongot` process) — not yet production-ready per MongoDB.
- MongoDB acquired Voyage AI; newer `mongot` versions support **automated embedding** with Voyage models.

| Pros (strengths) | Cons (limitations & watch-outs) |
|---|---|
| Keep vectors inside the same JSON documents your app already stores. | Best experience is on **Atlas** (managed); self-managed vector search is still preview. |
| Combined vector + full-text + filters in one aggregation pipeline. | Search runs in a separate process (`mongot`), so index updates are eventually consistent. |
| Managed on Azure, AWS and GCP via Atlas; search nodes can scale separately from database nodes. | Costs can climb with dedicated search nodes at scale. |
| Good developer experience for JavaScript/TypeScript and Python teams. | Less natural for heavy relational joins. |

- **Operational complexity & cost profile:** Low–Medium on Atlas. Cost = Atlas cluster tier + optional dedicated search nodes.
- **Best-fit tier:** **Startup / SMB** and **Mid-Market** teams already on MongoDB.
- **When to skip it:** You are not on MongoDB, or you need on-prem production vector search today.
- **Sources:** [MongoDB Community vector search (preview)](https://www.mongodb.com/docs/atlas/atlas-vector-search/)

### 6.4 Redis (Redis Query Engine & Vector Sets)

**What it is:** Redis is an in-memory data store famous for caching. It offers vector search through the **Redis Query Engine** (`FT.CREATE` / `FT.SEARCH`, with full-text, numeric, geo and hybrid queries) and, in **Redis 8**, a lighter native **vector set** type (`VADD` / `VSIM`).

| Pros (strengths) | Cons (limitations & watch-outs) |
|---|---|
| Very low latency — everything is in memory. | RAM is expensive — large corpora get costly fast. |
| Excellent for **semantic caching** (reuse answers to similar questions) and short-lived agent/chat memory. | Not ideal as the long-term system of record for documents. |
| Simple to add if Redis is already in your stack; managed on Azure (Azure Managed Redis), AWS and Redis Cloud. | Persistence/durability settings need care. |
| Supports hybrid text + vector + filters. | Licensing has changed over time (Redis 8 adds AGPL — a strict open-source licence — as an option). Ask your legal team. |

- **Operational complexity & cost profile:** Low–Medium. Cost dominated by memory size.
- **Best-fit tier:** All tiers as a **cache / memory layer**; SMB for small primary indexes.
- **When to skip it:** As the main store for tens of millions of chunks, or when budget is tight on RAM.
- **Sources:** [Redis vector sets & Query Engine](https://redis.io/docs/latest/develop/data-types/vector-sets/)

### 6.5 YugabyteDB (distributed PostgreSQL-compatible)

**What it is:** YugabyteDB is a distributed SQL database that speaks the PostgreSQL protocol. It supports the **pgvector** extension with a **distributed HNSW index** (`ybhnsw`). Data is split into **shards** (slices), each shard keeps its own part of the index, and a query runs on all shards in parallel.

| Pros (strengths) | Cons (limitations & watch-outs) |
|---|---|
| Postgres-style SQL plus horizontal scale and multi-region resilience. | More complex to operate and tune than single-node Postgres. |
| Geo-partitioning helps with **data residency** (keep EU data in the EU). | Not every Postgres extension is supported. |
| Survives node and zone failures — good for always-on, regulated systems. | Fan-out vector queries add network overhead. |
| Familiar pgvector syntax (`USING hnsw` maps to `ybhnsw`). | Smaller community for vector workloads. |

- **Operational complexity & cost profile:** Medium–High (distributed system). Managed option: YugabyteDB Aeon.
- **Best-fit tier:** **Enterprise** and fast-growing **Mid-Market** needing global scale, HA and residency.
- **When to skip it:** A single Postgres node (plus replicas) is enough — which is true for most SMBs.
- **Sources:** [YugabyteDB pgvector](https://docs.yugabyte.com/preview/explore/ysql-language-features/pg-extensions/extension-pgvector/)

### 6.6 DuckDB (vss extension)

**What it is:** DuckDB is an in-process analytics database ("SQLite for analytics" — it runs inside your program, with no server). Its **`vss`** extension adds HNSW vector indexes for array columns.

**Verified facts (checked Dec 2026):**
- HNSW persistence in `vss` is **experimental** (`SET hnsw_enable_experimental_persistence = true`); the index must fit in RAM, and DuckDB docs warn against production use because crash recovery (the write-ahead log, or WAL, that replays unsaved changes) is incomplete for custom indexes.

| Pros (strengths) | Cons (limitations & watch-outs) |
|---|---|
| Zero servers: runs inside a Python script, notebook or app. | Vector index persistence is experimental — not for production serving. |
| Great for **analysis, prototyping and offline evaluation** of embeddings with SQL. | Single process; not a multi-user server. |
| Reads Parquet/CSV directly from disk or object storage. | No built-in access control for multi-tenant apps. |

- **Operational complexity & cost profile:** Very low. Free and open source.
- **Best-fit tier:** **Startup / SMB** prototyping; analysts and data scientists in any tier.
- **When to skip it:** Production, multi-user, or always-on retrieval services.
- **Sources:** [DuckDB vss docs](https://duckdb.org/docs/stable/core_extensions/vss.html)

### 6.7 LanceDB

**What it is:** LanceDB is an open-source, embedded (runs in-process) vector database built on the **Lance** columnar file format. Data can sit on local disk or object storage (S3, Azure Blob, GCS). It supports vector, full-text and hybrid search with SQL-style filters, and is strong for **multimodal** data (images, audio, video plus embeddings).

| Pros (strengths) | Cons (limitations & watch-outs) |
|---|---|
| No server to run for small apps; also has a managed cloud/enterprise offering. | Embedded mode means you design concurrency and access control yourself. |
| Stores data on cheap object storage; versioning and schema evolution built in. | Younger ecosystem than Postgres or Elasticsearch. |
| Good fit for multimodal and ML training-data pipelines. | Enterprise governance features need the commercial offering. |
| Easy Python/TypeScript APIs. |  |

- **Operational complexity & cost profile:** Low (embedded). Storage cost ≈ object storage cost.
- **Best-fit tier:** **Startup / SMB**, ML teams in any tier, edge/desktop apps.
- **When to skip it:** You need a shared, governed, multi-team service with fine-grained RBAC today.
- **Sources:** [LanceDB docs](https://lancedb.github.io/lancedb/)

### 6.8 sqlite-vec

**What it is:** **sqlite-vec** is a small SQLite extension that adds vector tables (`vec0`) and nearest-neighbour search inside SQLite — the database that runs in phones, browsers and desktop apps.

**Verified facts (checked Dec 2026):**
- Still **pre-1.0**: latest stable v0.1.x provides brute-force KNN; ANN index features (e.g., DiskANN, IVF) are only in alpha pre-releases with expected breaking changes.

| Pros (strengths) | Cons (limitations & watch-outs) |
|---|---|
| Runs anywhere SQLite runs: mobile, desktop, edge devices, even WebAssembly. | Brute-force search in stable releases — fine for thousands to low hundreds of thousands of vectors, not millions. |
| Perfect for **offline / on-device** RAG and small personal knowledge bases. | Pre-1.0 API; expect changes. |
| Tiny footprint, open source. | No multi-user server features. |

- **Operational complexity & cost profile:** Very low.
- **Best-fit tier:** **Startup / SMB**, edge and desktop apps (e.g., a WPF engineering tool with local help search).
- **When to skip it:** Server-side, multi-user or large-scale retrieval.
- **Sources:** [sqlite-vec on GitHub](https://github.com/asg017/sqlite-vec)


## 6.9 Category summary

| Option | Open source? | Hybrid (text + vector) | Scale sweet spot (illustrative) | Best tier |
|---|---|---|---|---|
| PostgreSQL + pgvector / pgvectorscale | Yes | Yes (FTS; BM25 via extensions) | Up to tens of millions per node | SMB → Mid-Market |
| SQL Server 2025 / Azure SQL | No (commercial) | Yes (with T-SQL work) | Up to tens of millions | Mid-Market → Enterprise (Microsoft shops) |
| MongoDB Atlas | Source-available core; Atlas managed | Yes | Up to hundreds of millions with search nodes | SMB → Mid-Market |
| Redis | Yes (multiple licences) | Yes | Limited by RAM budget | All tiers as cache |
| YugabyteDB | Yes (Apache 2.0 core) | Via Postgres features | Large, multi-region | Enterprise |
| DuckDB vss | Yes | Limited | Prototyping / analytics | SMB, analysts |
| LanceDB | Yes (+ commercial) | Yes | Small to large on object storage | SMB, ML teams |
| sqlite-vec | Yes | Via SQLite FTS5 | Small, on-device | Edge / desktop |

## Takeaways for architects

- **Start here.** If your data already lives in Postgres or SQL Server, prototype there first and measure with your golden set (Chapter 5).
- **Move out only for a measured reason:** latency at p95, RAM cost, operational interference with OLTP, or missing search features.
- **Embedded options (DuckDB, LanceDB, sqlite-vec)** are underrated for evaluation pipelines and desktop/edge apps.

---
[Back to Table of Contents](../README.md) · Previous: [Chapter 5](../part-1-foundations/ch05-measuring-quality-evals-latency-cost.md) · Next: [Chapter 7 — Search-First & Hybrid Engines](ch07-search-first-hybrid-engines.md)
