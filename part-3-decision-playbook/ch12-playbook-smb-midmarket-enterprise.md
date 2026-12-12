# Chapter 12 — Playbooks: Startup/SMB, Mid-Market and Enterprise

> **In one sentence:** The right AI data stack depends less on the "best database" and more on your scale, team, and rules — start simple and grow only when measurements say so.

![Tiers and recommended stacks](../assets/images/06-smb-midmarket-enterprise-tiers.png)

*Figure 12.1 — Illustrative planning guide by tier (original chart; not hard limits). Microsoft Foundry was previously called Azure AI Foundry.*

> **Quick decoder for the acronyms in this chapter:**
> **SOC 2** — an audit report that shows a company handles customer data safely. **GDPR** — the EU privacy law. **HIPAA** — the US health-data privacy law. **SOX** — US rules for financial reporting. **EU AI Act** — the EU law on risky AI systems. **EU CRA (Cyber Resilience Act)** — EU rules for the security of products with digital parts. **SRE** — site reliability engineer (keeps services running). **DLP** — data-loss prevention. **DSPM** — Data Security Posture Management (a view of where sensitive data lives). **FinOps** — tracking and controlling cloud spend. **IaC** — Infrastructure as Code (cloud setup written as files). **Blue/green** — keep the old and new version side by side and switch over.

## 12.1 Startup / Small SMB blueprint

**Typical situation:** 1–5 engineers, no dedicated ops, data in one database plus a few SaaS tools, up to ~1M chunks, light compliance.

**Recommended stack:**
- **Database:** managed PostgreSQL with `pgvector` (or Azure SQL vectors if you are a Microsoft shop). Use full-text + vector hybrid in SQL.
- **Embeddings & LLM:** one hosted model provider (e.g., via Microsoft Foundry or another API).
- **Quick win:** **MindsDB** (open-source federated query engine; its company's commercial product is now called MindsHub) to query scattered SaaS/DB sources without building a copy-the-data (ETL) pipeline for each.
- **Local / desktop:** LanceDB or sqlite-vec for offline features (sqlite-vec is pre-1.0, so use it for small data).
- **Evals:** a simple golden-set script in CI (Chapter 5).

**Security minimums:** tenant/user filters in SQL (row-level security), secrets in a vault, no customer data in prompt logs without consent.

**Grow when:** p95 latency or recall misses targets at your scale, or vector load hurts your app database.

## 12.2 Mid-Market / scaling SaaS blueprint

**Typical situation:** platform team of 5–20, many tenants, ~1M–50M chunks, SOC 2 / GDPR / customer contracts.

**Recommended stack:**
- **Retrieval:** a hybrid engine — **Azure AI Search** (Azure), **OpenSearch/Elasticsearch** (multi-cloud or AWS) — or a vector DB such as **Qdrant/Weaviate** when filtering and multi-tenancy dominate.
- **Reranking:** managed semantic ranker or a hosted/self-hosted cross-encoder.
- **Pipelines:** event-driven ingestion (document change → chunk → embed → upsert) and a **separate permission-sync** path.
- **Zero-downtime re-indexing:** build a new index next to the old one (blue/green), test it with the golden set, switch an **alias** (a pointer name that apps use) to the new index, and keep the old one for rollback.
- **Cost guardrails:** per-tenant usage metering, caching (Redis semantic cache), and budgets/alerts.

**Security:** tenant isolation tested in evals, per-tenant encryption keys where contracts demand it, audit logs of retrieved document IDs.

**Grow when:** regulated customers arrive, data residency is required, or corpora reach 50M+ chunks.

## 12.3 Enterprise / Regulated blueprint (Azure-first example)

**Typical situation:** multiple teams, central platform, 50M+ chunks across domains, HIPAA / SOX / GDPR / EU AI Act / EU Cyber Resilience Act (CRA) obligations, data residency.

**Recommended stack:**
- **Platform:** **Microsoft Foundry (formerly Azure AI Foundry)** — Foundry Models, Agent Service and Foundry IQ.
- **Retrieval:** **Azure AI Search** for documents (hybrid + semantic ranker, document-level ACL with Entra ID, and Purview label enforcement, which is still preview as of Dec 2026); **Cosmos DB DiskANN** for app data, chat history and agent memory; **Milvus/Zilliz** or **YugabyteDB** where scale or multi-region needs demand.
- **Knowledge graph:** **Neo4j / GraphRAG** only for domains where relationships drive the questions (assets, supply chain, fraud, engineering systems).
- **Governance:** Microsoft Purview (classification, DLP, DSPM for AI), central model gateway (Azure API Management) for quotas, logging and policy.
- **Network:** private endpoints only, no public access, customer-managed keys where required.
- **Operations:** IaC (Bicep/Terraform), golden-set evals and red-team tests in CI/CD, tracing in Application Insights, FinOps dashboards per business unit.

**Security checklist:**
1. Permissions enforced **inside retrieval**, synced from the source of truth.
2. **Prompt-injection** defences for retrieved content (treat documents as untrusted input).
3. PII detection/redaction before indexing where policy requires.
4. Full audit trail: who asked, which documents were retrieved, which model answered.
5. Data residency mapped per index and per model deployment region.

## 12.4 Equivalent stacks on other clouds (summary)

| Tier | AWS-first | GCP-first |
|---|---|---|
| SMB | RDS/Aurora PostgreSQL + pgvector | Cloud SQL / AlloyDB + pgvector |
| Mid-Market | Amazon OpenSearch Service + Bedrock Knowledge Bases | Vertex AI Search or Vertex AI Vector Search + RAG Engine |
| Enterprise | Bedrock + AgentCore + OpenSearch / Aurora / S3 Vectors | Vertex AI / Gemini Enterprise + Vector Search + BigQuery |

## Takeaways for architects

- **Most organisations should start one tier *lower* than they think** and grow with evidence.
- **The jump from Mid-Market to Enterprise is mostly about governance**, not about vector speed.
- **Write the permission-sync design before the ingestion design.**

---
[Back to Table of Contents](../README.md) · Previous: [Chapter 11](ch11-master-comparison-matrix.md) · Next: [Chapter 13 — When NOT to Use a Vector Database](ch13-when-not-to-use-a-vector-database.md)
