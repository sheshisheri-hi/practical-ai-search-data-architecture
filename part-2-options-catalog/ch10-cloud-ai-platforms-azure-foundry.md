# Chapter 10 — Category 5: Cloud AI Platforms & Microsoft Foundry

> **In one sentence:** Cloud AI platforms bundle models, retrieval, agents, evaluation and governance — you trade some flexibility for speed, security integration and one support contract.

## 10.1 What a "cloud AI platform" gives you

A cloud AI platform is a **managed toolbox** that usually includes:

1. **Model catalogue** — chat, embedding and reranking models you deploy with a few clicks.
2. **Retrieval** — managed knowledge bases / vector stores connected to your data.
3. **Agents** — a runtime where an LLM can call tools (search, APIs, code) with memory and guardrails.
4. **Evaluation & monitoring** — quality, safety and cost tracking.
5. **Security & governance** — identity, network isolation, content safety, data-loss prevention, audit.

## 10.2 A naming note (to avoid confusion)

**Microsoft Foundry (formerly Azure AI Foundry)** — Microsoft renamed the platform at Ignite in November 2025. It is the same unified platform; you will see both names in blogs and docs, and the retrieval service is now often labelled "Foundry IQ (Azure AI Search)" in Microsoft Learn. Its parts include **Foundry Models**, **Foundry Agent Service**, **Foundry Tools**, and **Foundry IQ** (knowledge bases powered by Azure AI Search). This book uses "Microsoft Foundry" and mentions the old name where helpful.

## 10.3 Deep dive: Microsoft Foundry for retrieval

![Microsoft Foundry retrieval and security architecture](../assets/images/05-microsoft-foundry-architecture.png)

*Figure 10.1 — Simplified Microsoft Foundry (formerly Azure AI Foundry) retrieval and security view (original illustration; not an official Microsoft diagram).*

### Layer 1 — Data sources
SharePoint, OneLake/Fabric (Microsoft's analytics data lake), Blob/ADLS files (ADLS = Azure Data Lake Storage), Azure SQL, Cosmos DB, and SaaS/APIs. Azure AI Search **indexers** (built-in crawlers) can pull from many of these on a schedule.

### Layer 2 — Retrieval stores (pick one or combine)
| Store | Plain-English role | Choose it when |
|---|---|---|
| **Azure AI Search / Foundry IQ** | Managed hybrid search (BM25 + vectors + RRF) with **semantic ranker**, integrated vectorization, and **agentic retrieval** through knowledge bases that agents call (including via an MCP endpoint). | Default for document RAG and enterprise search on Azure. |
| **Azure Cosmos DB for NoSQL** | Operational JSON database with **DiskANN** vector index (GA since late 2024), full-text and hybrid search (GA 2025). *Filtered* vector search with DiskANN was announced as a **preview** optimisation in 2025 — check its status before you depend on it (Dec 2026). | App data, chat history and agent memory that also need vector search at global scale. |
| **Azure Database for PostgreSQL** | Managed Postgres with `vector`, `pg_diskann` and `azure_ai` (call Foundry/Azure OpenAI models from SQL). | Relational apps; SMB-style "one database" design inside Azure. |
| **Azure SQL / SQL Server 2025** | Native `VECTOR` type and DiskANN index. Index is **GA in Azure SQL Database**, **preview in SQL Server 2025** (Dec 2026; see Chapter 6). | Existing SQL Server estates. |

### Layer 3 — Identity & governance
- **Microsoft Entra ID**: Microsoft's identity service for users, groups and **managed identities** (identities for apps, so services can talk to each other without stored passwords). Use **RBAC** (role-based access control) on every resource and avoid API keys in production.
- **Document-level access**: Azure AI Search can filter results using Entra user/group IDs from the caller's token. This is generally available for common sources (SharePoint, ADLS Gen2, Blob RBAC, pushed ACLs). Enforcing **Purview sensitivity labels** at query time is still a **preview** feature (Dec 2026).
- **Microsoft Purview**: Microsoft's data-governance suite — data classification, sensitivity labels, **DLP** (data-loss prevention: rules that stop sensitive data leaking out), and **DSPM for AI** (Data Security Posture Management — a view of where sensitive data meets AI apps, including Foundry agents).
- **Network**: private endpoints (a private address for a cloud service inside your own virtual network, or **VNet**), VNet integration, and switching off public network access.
- **Safety**: Azure AI Content Safety and prompt shields, which help detect **prompt-injection** attempts (hidden instructions in text that try to hijack the AI).

### Layer 4 — Models & agents
- **Foundry Models**: deploy chat and embedding models (OpenAI models and many others) with quotas and regional choices.
- **Foundry Agent Service**: hosted agents (LLMs that can plan and use tools) with tools such as search, code, functions and **MCP** servers (Model Context Protocol — a standard way for agents to call tools), plus conversation state and tracing.
- **Evaluation & observability**: built-in evaluators and tracing into Azure Monitor / Application Insights.

### Pros, cons and fit

| Pros (strengths) | Cons (limitations & watch-outs) |
|---|---|
| Deepest integration with Microsoft 365, Entra ID, Purview and Defender — security is "native", not bolted on. | Many moving parts and fast-changing names/features; some key features are still preview (for example Purview label enforcement in Azure AI Search, Dec 2026). |
| Managed hybrid + semantic ranker + agentic retrieval with little custom code. | Per-unit pricing across several services; agentic retrieval and reranking add per-query cost. |
| Strong enterprise compliance posture and regional choices for data residency. | Azure lock-in at the platform layer (mitigate with open formats and an app-level retrieval interface). |
| One vendor for models, data, security and support. | Model quotas and regional availability can constrain rollouts. |

- **Operational complexity & cost profile:** Medium (managed services, but many to wire up with IaC). Costs come from AI Search tier, model tokens, Cosmos/Postgres/SQL, agent runtime, and monitoring.
- **Best-fit tier:** ⭐ **Enterprise / Regulated** on Azure; **Mid-Market** Microsoft shops.
- **When to skip it:** you are AWS- or GCP-first, need full on-prem, or are a small team for whom Postgres + one model API is enough.

## 10.4 Side-by-side: Microsoft Foundry vs. Amazon Bedrock vs. Google Vertex AI

| Area | Microsoft Foundry (Azure) | Amazon Bedrock (AWS) | Google Vertex AI / Gemini Enterprise (GCP) |
|---|---|---|---|
| **Managed RAG** | Foundry IQ knowledge bases on Azure AI Search (agentic retrieval) | **Bedrock Knowledge Bases** | **Vertex AI RAG Engine**, Vertex AI Search |
| **Vector store choices** | Azure AI Search, Cosmos DB, Azure PostgreSQL, Azure SQL, plus partners | OpenSearch Serverless/managed, Aurora PostgreSQL, Neptune Analytics, **S3 Vectors**, Pinecone, Redis, MongoDB Atlas | Vertex AI Vector Search, AlloyDB/Cloud SQL (pgvector), plus partners |
| **Agents** | Foundry Agent Service | Bedrock Agents, **AgentCore** | Agent Builder / Gemini Enterprise agent platform |
| **Identity** | Microsoft Entra ID | AWS IAM / Identity Center | Google Cloud IAM |
| **Governance** | Microsoft Purview (labels, DLP, DSPM for AI) | Bedrock Guardrails, Macie, Lake Formation | Dataplex, DLP / Sensitive Data Protection |
| **Best for** | Microsoft 365 / Entra-centric enterprises | AWS-native teams; widest vector-store choice | Data/analytics on BigQuery; Gemini-first teams |

*Product names in this space change often (for example, Google has been folding Vertex AI agent and search products under the Gemini Enterprise brand). Verify current names and features in each vendor's docs before deciding.*

## 10.5 Takeaways for architects

- **Pick the platform your identity and data already live in.** Security integration beats small feature differences.
- **Keep a thin retrieval interface in your app** so you can swap stores (Chapter 14 ADR).
- **Treat preview features as roadmap, not foundation**, for regulated production.
- **Use Infrastructure as Code (IaC — describing your cloud setup in files, with Bicep or Terraform) from day one.** Foundry setups have many resources and permissions.

## Sources checked (Dec 2026)
- [Microsoft Foundry: What is Foundry IQ?](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/what-is-foundry-iq)
- [Connect agents to Foundry IQ knowledge bases](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/foundry-iq-connect)
- [Azure AI Search hybrid search](https://learn.microsoft.com/en-us/azure/search/hybrid-search-overview)
- [Cosmos DB vector, full-text and hybrid search (blog)](https://devblogs.microsoft.com/cosmosdb/new-vector-search-full-text-search-and-hybrid-search-features-in-azure-cosmos-db-for-nosql/)
- [Azure PostgreSQL semantic search with azure_ai](https://learn.microsoft.com/en-us/azure/postgresql/azure-ai/generative-ai-semantic-search)
- [Amazon Bedrock Knowledge Bases](https://docs.aws.amazon.com/bedrock/latest/userguide/knowledge-base.html)
- [Vertex AI RAG Engine overview](https://cloud.google.com/vertex-ai/generative-ai/docs/rag-engine/rag-overview)

---
[Back to Table of Contents](../README.md) · Previous: [Chapter 9](ch09-federated-ai-data-layers-and-graphrag.md) · Next: [Part III — Chapter 11: Master Comparison Matrix](../part-3-decision-playbook/ch11-master-comparison-matrix.md)
