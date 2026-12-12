# Chapter 3 — How Vector Indexes Work (Without the Heavy Math)

> **In one sentence:** A vector index is a shortcut that finds the *nearly* closest vectors very fast, trading a tiny bit of accuracy for a huge gain in speed.

## 3.1 Why we need an index at all

The simplest way to find the closest vectors is to compare the question with **every** stored vector. This is called **brute force** or **flat / exact search**. It is perfectly accurate, and for a few thousand or even ~100,000 vectors it is often fast enough.

But at 10 million or 1 billion vectors, comparing against everything for every question is too slow and too expensive. So we use **Approximate Nearest Neighbour (ANN)** indexes. "Approximate" means: *we will almost always find the true closest items, but occasionally we may miss one.* The share of true neighbours we actually find is called **recall**. A recall of 0.95 means we found 95 of the 100 true best matches.

> **Everyday example:** finding a book in a library by walking every shelf (brute force) vs. using the catalogue and the section signs (an index). The signs get you to the right aisle almost every time, far faster.

## 3.2 The main index families

### Flat (brute force)
- **How it works:** compare with everything.
- **Good:** 100% recall, no tuning, instant updates. Great as the "answer key" when you measure other indexes.
- **Bad:** slows down linearly as data grows.

### IVF — Inverted File (clustering)
- **How it works:** group vectors into clusters (like neighbourhoods). At query time, only search the few clusters closest to the question. The number of clusters searched is often called **nprobe**.
- **Good:** low memory, simple, scales well; pairs well with compression.
- **Bad:** needs a "training" step on sample data (the system learns where the clusters should be); recall drops if your data changes a lot over time or `nprobe` is too low.

### HNSW — Hierarchical Navigable Small World (graph)
- **How it works:** each vector is linked to its close neighbours, in several layers — like a highway network with motorways (top layer), main roads, and local streets (bottom layer). A search starts on the motorway and zooms in.
- **Good:** very fast and accurate; the default in most databases (pgvector, Qdrant, Weaviate, Redis, OpenSearch, Elasticsearch and more).
- **Bad:** the graph usually lives in **RAM**, so memory cost grows quickly; building it is slower; heavy deletes can degrade it.
- **Key knobs (settings you can tune):** `M` (how many links each node has), `ef_construction` (how much effort is spent when building the graph) and `ef_search` (how much effort is spent per query — higher means better recall but slower answers).

### DiskANN (SSD-friendly graph)
- **How it works:** a graph index designed (originally by Microsoft Research) to keep most of the data on fast **SSD** instead of RAM, with a small compressed copy in memory to guide the search.
- **Good:** much lower memory cost for very large collections; strong recall and latency.
- **Where you will meet it:** Azure Cosmos DB, Azure SQL, SQL Server 2025 (where the vector index is still a **preview** feature as of Dec 2026 — see Chapter 6), Azure Database for PostgreSQL (`pg_diskann`), and `pgvectorscale`'s StreamingDiskANN for PostgreSQL.

### Quantization (compression add-on)
**Quantization** stores each vector with fewer bits — like saving a photo as a smaller JPEG.
- **Scalar quantization (SQ):** 32-bit floats → 8-bit integers (~4× smaller).
- **Product quantization (PQ):** split each vector into pieces and store a short code per piece (often 10–60× smaller).
- **Binary quantization (BQ):** keep only 1 bit per dimension (~32× smaller); very fast, but needs a **rescoring** step with the full vectors to recover accuracy.

Most systems combine quantization with HNSW, IVF or DiskANN, then **rescore** the top candidates with the original vectors.

![Vector index trade-offs](../assets/images/02-vector-index-tradeoffs.png)

*Figure 3.1 — Qualitative trade-offs for planning (original chart; ratings are relative, not benchmark results).*

## 3.3 The memory math you should know (illustrative)

A float32 number takes 4 bytes. So **one 1,536-dimension vector ≈ 6 KB** before any index overhead.

| Vectors | Raw float32 size (1,536 dims) | With 8-bit SQ (~4×) | With binary (~32×) |
|---|---|---|---|
| 1 million | ~6 GB | ~1.5 GB | ~0.2 GB |
| 10 million | ~61 GB | ~15 GB | ~1.9 GB |
| 100 million | ~614 GB | ~154 GB | ~19 GB |

*Illustrative planning arithmetic only (vectors × dimensions × bytes). Real systems add index structures, metadata and replicas — often 1.5–3× more. Always measure on your own setup.*

This table is why **DiskANN and quantization matter**: at 100 million vectors, keeping full-precision HNSW in RAM is a serious monthly bill.

## 3.4 Filtering makes indexes harder

Real queries almost always have filters: *"only documents from tenant 42"*, *"only HR policies"*, *"only documents this user can see"*.

- **Post-filtering:** search first, filter after. Risk: you ask for the top 10, filter removes 9, and the user sees 1 result.
- **Pre-filtering:** filter first, then search inside the subset. Accurate, but can be slow if the subset is huge or the index cannot cooperate.
- **Filter-aware search:** modern engines keep searching until enough results pass the filter. Examples: Qdrant, Weaviate, Milvus, pgvector 0.8+ ("iterative scans"), pgvectorscale, Cosmos DB and Azure AI Search.

**Test your filters with realistic selectivity** (e.g., a tenant that owns 0.1% of the data). This is where many "fast in the demo" systems fall over.

## 3.5 Takeaways for architects

- **Under ~100K vectors, brute force is often fine.** Do not over-engineer.
- **HNSW is the default; RAM is its price.** Watch memory as you grow.
- **Over ~50–100M vectors, look at DiskANN-style indexes and quantization** to keep costs sane.
- **Always measure recall against a flat baseline** on a sample, and re-check after tuning or upgrades.
- **Filtering behaviour is a selection criterion**, not a detail.

## 3.6 Check yourself

1. What does "recall 0.9" mean in plain words?
2. Why does HNSW get expensive at large scale?
3. What can go wrong with post-filtering for a small tenant?

---
[Back to Table of Contents](../README.md) · Previous: [Chapter 2](ch02-embeddings-vectors-made-simple.md) · Next: [Chapter 4 — Hybrid Search, Filtering and Reranking](ch04-hybrid-search-filtering-reranking.md)
