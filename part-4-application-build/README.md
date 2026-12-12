# Part IV — Architecture Assessment & Building the Final Application

> **Status:** 🟡 **Ready for ADR & App Build** — scaffold only. Nothing here is decided yet. Sheshi reviews Parts I–III, then we pick the stack together in Chapter 14.

## How Part IV works

Part IV follows the **two-phase plan** agreed for this book:

1. **Phase 2 — Decision gate:** write the Architecture Decision Record (ADR) using the scoring template from [Chapter 11](../part-3-decision-playbook/ch11-master-comparison-matrix.md#114-weighted-scoring-template-use-in-your-adr).
2. **Phase 3 — Build and write in parallel:** build each milestone of the reference app, measure it with the golden set, then write the chapter from what actually happened (real numbers only).

## Proposed reference app (to confirm)

**Working idea:** an *Engineering & Support Knowledge Hub* that answers questions over **unstructured documents** (runbooks, manuals, PDFs) and **structured records** (customers, assets, tickets), with document-level security.

Open decisions for Sheshi:
- [ ] Domain confirmed (engineering/support hub vs. another domain)
- [ ] Language: Python (FastAPI) vs. C#/.NET vs. both
- [ ] Target cloud: Azure-first (default assumption) vs. multi-cloud
- [ ] Shortlisted stacks to benchmark (e.g., Postgres + pgvector, Azure AI Search / Foundry IQ in Microsoft Foundry, Qdrant, MindsDB)
- [ ] Golden-set source (real anonymised questions vs. synthetic + reviewed)

## Chapter plan

### Chapter 14 — Our Architecture Decision Record (ADR)
- Context, requirements (functional, security, latency, cost, ops)
- Shortlist from Part III and weighted scores from real tests
- Decision, consequences, rejected options and why
- Review/expiry date for the decision

### Chapter 15 — App Build Step 1: Data Ingestion, Chunking & Metadata Pipeline
- Source connectors, document parsing, structure-aware chunking
- Metadata schema (incl. ACL groups, model version, timestamps)
- Idempotent upserts (safe to re-run without creating duplicates) and change detection
- Deliverables: code, schema, Mermaid pipeline diagram

### Chapter 16 — App Build Step 2: Hybrid Search, Filtering & Retrieval Evaluation
- Hybrid query + RRF (Reciprocal Rank Fusion) + reranker; filter design
- Golden set, Recall@K / MRR / faithfulness, p95 latency, cost per 1,000 queries
- Deliverables: eval harness in CI, measured results table (real numbers only)

### Chapter 17 — App Build Step 3: Security, Access Control & Guardrails
- Document-level RBAC (role-based access control) with Microsoft Entra ID groups; a separate permission-sync path
- Prompt-injection defence for retrieved content; PII (personally identifiable information) handling
- Security tests in the eval suite (zero leakage target)

### Chapter 18 — App Build Step 4: Cloud Deployment, Monitoring & Operations
- IaC (Infrastructure as Code, using Bicep or Terraform), private networking, managed identities
- Observability (traces of retrieved chunks), dashboards, alerts
- Zero-downtime re-embedding / blue-green indexes (old and new side by side), backups, FinOps (cloud cost control)

---
[Back to Table of Contents](../README.md) · Previous: [Chapter 13](../part-3-decision-playbook/ch13-when-not-to-use-a-vector-database.md)
