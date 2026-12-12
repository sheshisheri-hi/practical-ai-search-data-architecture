# Chapter 11 — Master Comparison Matrix & Decision Flowchart

> **In one sentence:** Compare options on the same scorecard, then let your real constraints — data location, scale, security, and team skills — make the decision.

## 11.1 How to read the matrix

> **Important:** the stars below are **illustrative architectural assessments** written by the author from the capability research in Part II (checked Dec 2026). They are **not lab benchmarks**, and nobody measured these products side by side. Use them to build a short list, then test your short list with your own golden set (Chapter 5).

How to read the stars: ★ is low and ★★★★★ is high. For **"Ease of ops"** the scale is flipped on purpose — **more stars = less operational effort** — so that *more stars is always better* in every column except where noted. The ratings match the pros and cons in Chapters 6–10. A **†** means a key capability is still **preview or experimental** as of Dec 2026 (see section 11.5).

## 11.2 Master matrix

| Option | Category | Hybrid search | Filtering & multi-tenancy | Scale ceiling | Ease of ops (★ = heavy effort, ★★★★★ = very little) | Security / governance integration | Lock-in risk (lower is better) | Best tier |
|---|---|---|---|---|---|---|---|---|
| PostgreSQL + pgvector/pgvectorscale | 1 Operational | ★★★ | ★★★★ (RLS) | ★★★ | ★★★★★ | ★★★★ | Low | SMB → Mid |
| SQL Server 2025 / Azure SQL † | 1 Operational | ★★★ | ★★★★ | ★★★ | ★★★★★ (if SQL shop) | ★★★★★ (Entra) | Medium | Mid → Ent (MS shops) |
| MongoDB Atlas (self-managed † preview) | 1 Operational | ★★★★ | ★★★★ | ★★★★ | ★★★★ | ★★★★ | Medium | SMB → Mid |
| Redis | 1 Operational | ★★★ | ★★★ | ★★ (RAM cost) | ★★★★ | ★★★ | Low | Cache, all tiers |
| YugabyteDB | 1 Operational | ★★★ | ★★★★ | ★★★★★ | ★★ | ★★★★ | Low | Enterprise |
| DuckDB † / LanceDB / sqlite-vec † | 1 Embedded | ★★–★★★ | ★★ | ★★ | ★★★★★ | ★ | Low | SMB, edge, eval |
| Azure AI Search / Foundry IQ † | 2 Search | ★★★★★ | ★★★★★ (doc ACL) | ★★★★ | ★★★★ | ★★★★★ (Purview labels †) | Medium–High | Mid → Ent |
| Elasticsearch | 2 Search | ★★★★★ | ★★★★ | ★★★★★ | ★★ | ★★★★ | Medium | Mid → Ent |
| OpenSearch | 2 Search | ★★★★ | ★★★★ | ★★★★★ | ★★ | ★★★★ | Low | Mid → Ent |
| Typesense | 2 Search | ★★★★ | ★★★ | ★★★ | ★★★★★ | ★★ | Low | SMB |
| Qdrant | 3 Vector | ★★★★ | ★★★★★ | ★★★★★ | ★★★★ | ★★★ | Low | Mid |
| Milvus / Zilliz | 3 Vector | ★★★★ | ★★★★ | ★★★★★ | ★★ (self) / ★★★★ (Zilliz) | ★★★ | Low | Enterprise |
| Weaviate | 3 Vector | ★★★★ | ★★★★★ | ★★★★ | ★★★★ | ★★★ | Low | SMB → Mid |
| Pinecone | 3 Vector | ★★★ | ★★★★ | ★★★★★ | ★★★★★ | ★★★ | High | Startup → Mid |
| FAISS (library, not a database) | 3 Library | ★ | ★ | ★★★★ (needs your own engineering) | ★★ (you build the rest) | ★ | Low | Research, offline jobs |
| Chroma | 3 Vector | ★★★ | ★★★ | ★★★ | ★★★★★ | ★★ | Low | Startup |
| Vespa | 3 Vector/Search | ★★★★★ | ★★★★ | ★★★★★ | ★ | ★★★ | Low | Enterprise |
| turbopuffer | 3 Vector | ★★★★ | ★★★★ | ★★★★★ | ★★★★★ | ★★ | High | Mid SaaS |
| MindsDB (MindsHub commercial) | 4 Federated | ★★★★ (KB) | ★★ (per-user) | ★★★ | ★★★ | ★★ | Low–Medium | SMB → Mid |
| Neo4j / GraphRAG | 4 Graph | ★★★★ | ★★★★ | ★★★★ | ★★ | ★★★ | Medium | Mid → Ent |
| Deep Lake | 4 Multimodal lakehouse | ★★★ | ★★★ | ★★★★ | ★★★★ | ★★ | Medium | ML teams, SMB → Mid |
| Databricks AI Search (formerly Mosaic AI Vector Search) / Snowflake Cortex Search | 4 Lakehouse | ★★★★ | ★★★★ | ★★★★★ | ★★★★ | ★★★★★ (catalog) | High | Mid → Ent |
| Microsoft Foundry (formerly Azure AI Foundry) † | 5 Platform | ★★★★★ | ★★★★★ | ★★★★★ | ★★★ | ★★★★★ | High | Enterprise (and Mid-Market Microsoft shops) |
| Amazon Bedrock | 5 Platform | ★★★★ | ★★★★ | ★★★★★ | ★★★ | ★★★★ | High | Enterprise (AWS) |
| Google Vertex AI | 5 Platform | ★★★★ | ★★★★ | ★★★★★ | ★★★ | ★★★★ | High | Enterprise (GCP) |

## 11.3 Decision flowchart

```mermaid
flowchart TD
    S["Start: you have a golden set<br/>and clear requirements"] --> A{"Fewer than ~1M chunks<br/>and data already in Postgres,<br/>SQL Server or MongoDB?"}
    A -->|Yes| OP["Category 1: add vectors to<br/>your operational database"]
    A -->|No| B{"Data spread across many<br/>live systems and freshness<br/>matters most?"}
    B -->|Yes| FED["Category 4: federated query<br/>(e.g. MindsDB, plus a knowledge base)"]
    B -->|No| C{"Data already governed in<br/>Databricks or Snowflake?"}
    C -->|Yes| LH["Category 4: lakehouse AI search"]
    C -->|No| D{"Strong keyword precision,<br/>facets or doc-level ACL needed?"}
    D -->|Yes| E{"Azure-first enterprise?"}
    E -->|Yes| AZ["Azure AI Search / Foundry IQ<br/>(within Microsoft Foundry)"]
    E -->|No| ES["Elasticsearch or OpenSearch"]
    D -->|No| F{"100M+ vectors, heavy filtering<br/>or many tenants?"}
    F -->|Yes| VDB["Category 3: Qdrant, Milvus,<br/>Weaviate or turbopuffer"]
    F -->|No| OP
    OP --> G{"Relationship or whole-corpus<br/>questions proven important?"}
    AZ --> G
    ES --> G
    VDB --> G
    G -->|Yes| GR["Add Neo4j or GraphRAG<br/>for those questions only"]
    G -->|No| DONE["Measure, then ship"]
    GR --> DONE
```

*Figure 11.1 — Decision flowchart (original Mermaid diagram). Use it to build a short list of 2–3 options, then test them with your golden set.*

## 11.4 Weighted scoring template (use in your ADR)

| Criterion | Example weight | Option A score (1–5) | Option B score (1–5) |
|---|---|---|---|
| Retrieval quality on our golden set (Recall@10, MRR) | 25% | | |
| Security fit (doc-level ACL, identity, network) | 20% | | |
| p95 latency at expected load | 10% | | |
| 3-year total cost of ownership (illustrative model) | 15% | | |
| Operational effort with our team's skills | 15% | | |
| Portability / exit strategy | 5% | | |
| Ecosystem & support maturity | 10% | | |
| **Weighted total** | **100%** | | |

> **Tip:** decide weights **before** testing products, so the scores cannot be bent toward a favourite.

## 11.5 Preview and fast-changing features (status as of Dec 2026)

Treat **preview** features as roadmap, not foundation, for regulated production. Re-check each item before you commit.

| Feature | Status (Dec 2026) | What to do |
|---|---|---|
| SQL Server 2025 vector index and `VECTOR_SEARCH` (DiskANN) | **Preview** (needs `PREVIEW_FEATURES = ON`) | Use exact search on-prem, or use Azure SQL Database where it is GA. |
| Azure AI Search: Purview sensitivity label enforcement and OneLake source permissions | **Preview** | Use group/ACL filters (GA for common sources) and treat labels as a bonus. |
| Azure AI Search: document-level ACL for SharePoint, ADLS Gen2, Blob RBAC and pushed ACLs | **GA** in REST API `2026-10-01` | Prefer GA API versions in production. |
| Cosmos DB filtered vector search with DiskANN (filter-aware optimisations) | **Preview** (announced 2025) | Test your filters and confirm status in the docs. |
| MongoDB Community Edition vector search (self-managed) | **Public preview** | Use Atlas for production. |
| DuckDB `vss` HNSW index persistence | **Experimental** | Use for analysis only. |
| sqlite-vec approximate indexes | **Alpha** (stable releases are brute-force) | Fine for small, on-device data. |
| Pinecone dedicated read nodes | **Public preview** (announced Dec 2025) | Confirm current status. |
| Microsoft GraphRAG: LazyGraphRAG | Offered through Microsoft products; check whether it is in the open-source package | Verify before planning around it. |

## Takeaways for architects

- Use the matrix to **shortlist**, and your golden set to **decide**.
- **Security and ops effort** usually outweigh small quality differences between good options.
- **Record the decision** in an ADR, including options you rejected and why (Chapter 14).

---
[Back to Table of Contents](../README.md) · Previous: [Chapter 10](../part-2-options-catalog/ch10-cloud-ai-platforms-azure-foundry.md) · Next: [Chapter 12 — Playbooks by Tier](ch12-playbook-smb-midmarket-enterprise.md)
