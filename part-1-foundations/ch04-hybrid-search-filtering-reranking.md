# Chapter 4 — Hybrid Search, Metadata Filtering and Reranking

> **In one sentence:** Production retrieval is a small pipeline — filter for security, search two ways, merge, rerank — not a single vector lookup.

## 4.1 The production retrieval pipeline

```mermaid
flowchart LR
    Q["User question"] --> U["Who is the user?<br/>(groups, tenant, region)"]
    U --> F["Build security and<br/>metadata filter"]
    Q --> E["Create query embedding"]
    F --> K["Keyword search (BM25)<br/>with filter"]
    F --> V["Vector search (ANN)<br/>with filter"]
    E --> V
    K --> M["Merge lists<br/>(RRF or weighted)"]
    V --> M
    M --> R["Rerank top 30-50<br/>(cross-encoder)"]
    R --> T["Top 5-10 chunks<br/>with citations"]
    T --> L["LLM writes answer<br/>grounded in chunks"]
```

*Figure 4.1 — A typical hybrid retrieval pipeline (original Mermaid diagram).*

Every box is a place where quality, latency, cost or security can go wrong. The rest of this chapter walks through them.

## 4.2 Metadata filtering

**Metadata** is the "label on the box": tenant, department, document type, date, language, product, and access groups.

Filters do three jobs:

1. **Security** — only search what this user may see (**must** happen inside the search, never after the LLM).
2. **Relevance** — "only current policies", "only product X".
3. **Speed** — searching a smaller slice is cheaper.

**RBAC (Role-Based Access Control)** means permissions come from roles or groups (for example, *Finance-Readers*) instead of being set person by person. An **ACL (Access Control List)** is the list attached to one document that says who may read it.

In retrieval, we usually copy each document's allowed groups into the chunk's metadata. Then, at query time, we filter by the groups the current user belongs to.

Some platforms can do this natively. For example, Azure AI Search can filter results using **Microsoft Entra ID** (Microsoft's identity service, where your users and groups live) user and group IDs. It can also respect **Microsoft Purview** sensitivity labels (Purview is Microsoft's data-governance suite; a label is a tag such as "Confidential" on a file). **Status as of Dec 2026:** document-level permission filtering for common sources is generally available, but Purview label enforcement is still in **preview**. Check the docs before you rely on it.

> **Watch-out:** permissions change. If someone leaves the Finance group today, your index must stop returning Finance documents to them today — not after next week's re-index. Design a **permission sync** path separate from the content re-embedding path.

## 4.3 Merging keyword and vector results

| Method | Plain-English idea | Pros | Cons |
|---|---|---|---|
| **Reciprocal Rank Fusion (RRF)** | Score each document by its *position* in each list; top spots count most. | No tuning of score scales; robust default. Used by Azure AI Search, OpenSearch, Elasticsearch, Qdrant and others. | Ignores how *confident* each list was. |
| **Weighted score blend (alpha)** | Normalise both scores, then mix, e.g. 0.7 vector + 0.3 keyword. | Tunable to your data (Weaviate, Typesense, MindsDB expose an alpha). | Needs evaluation to pick the weight; can drift. |
| **Learned ranking** | A model combines many signals (freshness, clicks, BM25, vector score). | Best quality at scale (Vespa excels here). | Needs data, ML skills and monitoring. |

## 4.4 Reranking

A **reranker** (often a *cross-encoder*) reads the question and each candidate chunk **together** and gives a sharper relevance score. Fast search narrows millions to ~50; the reranker picks the best ~5–10.

- **Pros:** often the single biggest quality jump after hybrid search.
- **Cons:** adds latency (tens to hundreds of milliseconds) and per-query cost.
- **Options:** built into Azure AI Search (semantic ranker), Pinecone and Cohere-hosted rerank models, Elastic, Vespa ranking, open-source cross-encoders you host yourself.

## 4.5 Query rewriting and "agentic retrieval"

Users write messy questions. Two common upgrades:

- **Query rewriting:** an LLM turns "and what about for contractors?" into a full standalone question using the chat history.
- **Agentic retrieval:** an LLM *plans* the search — splits a complex question into several sub-queries, runs them (possibly against several sources), and merges the results. Microsoft Foundry IQ knowledge bases (built on Azure AI Search) offer this as a managed feature; you can also build it yourself with agent frameworks.

Agentic retrieval improves hard, multi-part questions but adds **LLM cost and latency per query**. Use it where questions are genuinely complex, and keep a simple path for simple questions.

## 4.6 Practical defaults (a starting point, not a law)

| Setting | Sensible starting point |
|---|---|
| Candidates from each of keyword and vector | 50 |
| Merge | RRF |
| Rerank | Top 30–50 → keep 5–10 |
| Chunk size | A few hundred tokens with small overlap; structure-aware where possible |
| Security filter | Always on, applied inside the search engine |
| Evaluation | Run the golden question set (Chapter 5) on every change |

## 4.7 Takeaways for architects

- **Hybrid + rerank + security filter** is the baseline for user-facing RAG.
- **Never enforce permissions only in the prompt.** Filter in the retrieval layer.
- **Keep the pipeline observable:** log which chunks were retrieved and why, so you can debug bad answers.
- **Add agentic retrieval selectively** — it is a cost and latency multiplier.

## 4.8 Check yourself

1. Why is "the LLM will ignore documents the user cannot see" not a security control?
2. When would you prefer a weighted blend over RRF?
3. Where would you put query rewriting in Figure 4.1?

---
[Back to Table of Contents](../README.md) · Previous: [Chapter 3](ch03-vector-indexes-without-heavy-math.md) · Next: [Chapter 5 — Measuring Quality First](ch05-measuring-quality-evals-latency-cost.md)
