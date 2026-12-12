# Chapter 13 — When NOT to Use a Vector Database

> **In one sentence:** A vector database is a tool for fuzzy, meaning-based retrieval — if your questions are exact, structured or small, simpler tools are cheaper, safer and easier to run.

## 13.1 Common cost and complexity traps

| Trap | What happens | Better choice |
|---|---|---|
| **Structured questions** ("total sales in Q3 by region") | Vector search returns "similar-looking" rows, not correct totals. | Plain SQL, or text-to-SQL with guardrails. |
| **Exact lookups** (order ID, part number, error code) | Embeddings blur near-identical codes. | Keyword/BM25 or a database index. |
| **Tiny corpora** (a few thousand documents) | You run and pay for infrastructure you do not need. | Brute-force search in memory, Postgres, or long-context LLM prompts. |
| **Data duplicated everywhere** | Sync jobs break; stale or leaked data appears in answers. | Search in the system of record, or federated query (e.g., MindsDB). |
| **Permissions not copied correctly** | Users see documents they should not. | Keep retrieval in a store that already enforces permissions, or delay launch. |
| **"We need a vector DB" before evals** | No way to know if it helped. | Build the golden set first (Chapter 5). |
| **Re-embedding forgotten** | New model = full rebuild; nobody budgeted it. | Plan model versioning and blue/green indexes. |
| **Vector store as primary database** | Weak transactions, backups or audit. | Keep a real system of record; treat the index as rebuildable. |

## 13.2 The escape hatches

1. **Plain SQL** — for counts, totals, filters and joins.
2. **Keyword search / BM25** — for exact terms and compliance search.
3. **Federated query (e.g., MindsDB — one engine that asks many live systems at once)** — to query live systems without copying data.
4. **Long-context prompting** — for small, stable document sets, simply paste the documents into the model's prompt (a long-context model can read very large prompts; watch the cost per query).
5. **Existing database + pgvector / SQL vectors** — before adding a new product.

## 13.3 The 8-point checklist — answer before adding a vector database

1. **Do we have a golden set** and baseline scores from keyword or SQL search?
2. **Are most questions fuzzy / natural-language**, rather than exact or numeric?
3. **Is the corpus big enough** that brute force or a single database cannot meet p95 targets?
4. **Can we copy permissions reliably** and keep them in sync within our agreed time (e.g., minutes)?
5. **Do we know the re-embedding plan** (model versioning, rebuild time, cost)?
6. **Is there a clear owner** for operations, backups, upgrades and on-call?
7. **Have we modelled 3-year TCO** (infrastructure + people), not just the first invoice?
8. **Do we have an exit plan** (open formats, a retrieval interface in our code, export path)?

If you answer **"no" to two or more**, pause and use an escape hatch first.

## 13.4 Migration triggers — signals to move *to* (or *away from*) a vector database

**Move to a dedicated engine when:**
- p95 latency or Recall@10 misses targets after reasonable tuning in your current database.
- Vector queries measurably slow down transactional workloads.
- The RAM cost of HNSW in your database exceeds the cost of a dedicated, compressed or DiskANN-based engine.
- You need multi-tenant isolation or features your database lacks.

**Move away (or simplify) when:**
- Usage is low and the extra system costs more than it delivers.
- Most real queries turn out to be exact or structured.
- Security reviews keep finding permission-sync gaps.
- A platform you already run (Postgres, SQL Server, lakehouse) now offers "good enough" vector search.

## Takeaways for architects

- **Saying "not yet" to a new database is a valid architecture decision** — record it in an ADR.
- **Simple, measured, secure** beats **fancy, unmeasured, leaky** every time.

---
[Back to Table of Contents](../README.md) · Previous: [Chapter 12](ch12-playbook-smb-midmarket-enterprise.md) · Next: [Part IV — Application Build](../part-4-application-build/README.md)
