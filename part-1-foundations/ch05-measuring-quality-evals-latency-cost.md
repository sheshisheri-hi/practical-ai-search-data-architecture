# Chapter 5 — Measuring Quality First (Evals, Latency and Cost)

> **In one sentence:** If you cannot measure retrieval quality, you cannot choose a database, tune an index, or safely change a model — so build the scorecard before the system.

## 5.1 Why "it looks good in the demo" is not enough

Demos use the 5 questions the builder already knows work. Real users ask the other 5,000. Without measurements, every change — a new chunk size, a different embedding model, a new database — is a guess.

**Evaluation ("evals")** means running a fixed set of realistic questions through your system and scoring the results automatically, every time something changes. Think of it as unit tests for search quality.

## 5.2 Build a "golden set"

A **golden set** is a list of questions with known good answers or known relevant documents.

1. Collect **50–200 real questions** (from search logs, support tickets, interviews with users).
2. For each, record the **document IDs that should be found** (and, optionally, a reference answer).
3. Include hard cases: exact codes, synonyms, multi-part questions, questions with **no** answer, and questions where the user **should not** see the answer (security tests).
4. Store it in source control next to the code. Review it with domain experts.

An LLM can help *draft* questions from your documents, but **humans should review** them.

## 5.3 The scorecard used throughout this book

| Area | Metric | Plain-English meaning |
|---|---|---|
| **Retrieval** | **Recall@K** | Of the documents that should be found, how many appear in the top K? |
| | **Precision@K** | Of the top K results, how many are actually relevant? |
| | **MRR (Mean Reciprocal Rank)** | How high does the first correct result appear, on average? (1st place = 1, 2nd = 0.5, 3rd = 0.33 ...) |
| | **nDCG@K** | Like MRR but rewards putting the *most* relevant items highest. |
| **Answer** | **Faithfulness / groundedness** | Does the answer only say things supported by the retrieved chunks? |
| | **Answer relevance** | Does it actually answer the question? |
| | **Citation accuracy** | Do the citations point to the right sources? |
| **Security** | **Leakage rate** | How often does a user see content they should not? *Target: zero.* |
| **Speed** | **p50 / p95 / p99 latency** | Typical, slow, and very slow response times. Users feel p95. |
| **Cost** | **Cost per 1,000 queries** and **monthly run cost** | Embedding + search + rerank + LLM + infrastructure. |
| **Operations** | **Index freshness** and **re-index time** | How stale is the data? How long to rebuild everything? |

## 5.4 Tools that help (pick one, do not over-invest)

- **Open-source eval libraries** such as Ragas, DeepEval, or TruLens (LLM-as-judge for faithfulness and relevance).
- **Platform evaluators** — Microsoft Foundry, Amazon Bedrock and Google Vertex AI all offer built-in evaluation features for RAG and agents.
- **Plain scripts** — a 100-line Python script computing Recall@K and MRR against your golden set is often the most valuable eval you will ever write.

> **Caution on "LLM as judge":** it is useful but not perfect. Spot-check its scores against human judgement, and keep the judge model fixed so scores stay comparable over time.

## 5.5 Latency budget (illustrative)

A simple way to keep latency honest is to give every step a budget:

| Step | Illustrative budget |
|---|---|
| Query embedding | 20–80 ms |
| Hybrid search | 20–150 ms |
| Rerank top 50 | 50–300 ms |
| LLM answer (streamed, first token) | 300–1,500 ms |
| **Total to first token** | **~0.5–2 s** |

*Illustrative planning ranges, not measured benchmarks. Your numbers will depend on region, model, data size and load. Measure p95 under realistic concurrency.*

## 5.6 Cost thinking (illustrative)

Monthly cost usually comes from five buckets:

1. **Embedding** (one-time for the corpus + ongoing for updates and every query).
2. **Storage and index serving** (RAM/SSD/nodes or a managed service tier).
3. **Reranking** (per query).
4. **LLM generation** (usually the largest per-query cost).
5. **People and operations** (often the largest *real* cost, and the one teams forget).

When comparing databases in Part II, compare **total cost of ownership (TCO)**, not only the price of the database.

## 5.7 Make evals part of CI/CD

**CI/CD** is the automatic pipeline that builds, tests and ships your code on every change. Add your evals to it.

- Run the golden set on every pull request that touches chunking, embeddings, prompts, indexes or the database.
- **Fail the build** if Recall@10 or faithfulness drops beyond an agreed threshold, or if any security test leaks.
- Track trends on a dashboard. Small regressions add up.

## 5.8 Takeaways for architects

- **Golden set first, database second.** You will use it to make every decision in Parts II–IV.
- **Security tests belong in the eval suite**, with a zero-tolerance target.
- **Measure p95, not averages.**
- **Count people and operations in cost**, not just the cloud bill.

## 5.9 Check yourself

1. What is the difference between Recall@10 and Precision@10?
2. Name three kinds of "hard" questions to include in a golden set.
3. Which cost bucket is easiest to forget?

---
[Back to Table of Contents](../README.md) · Previous: [Chapter 4](ch04-hybrid-search-filtering-reranking.md) · Next: [Part II — Chapter 6: Operational Databases with Vector Support](../part-2-options-catalog/ch06-operational-databases-with-vector.md)
