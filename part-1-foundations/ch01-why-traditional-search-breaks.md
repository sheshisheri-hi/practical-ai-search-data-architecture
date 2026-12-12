# Chapter 1 — Why Traditional Search Breaks in the AI Era

> **In one sentence:** Keyword search finds *words*, AI search finds *meaning*, and real systems need both.

## 1.1 A small story to start

Imagine a support engineer types this into the company wiki:

> "How do I reset my VPN after a password change?"

The best answer in the wiki is titled **"Re-authenticating remote access after a credential update."** It does not contain the words *VPN*, *reset*, or *password*. A classic keyword search engine will probably never show it. The engineer gives up, opens a ticket, and someone else spends 20 minutes answering a question that was already answered.

That gap — between the words people *type* and the meaning they *intend* — is the whole reason this book exists.

## 1.2 How keyword search works (and why it is still great)

**Keyword search** looks for the exact words you typed. Think of the index at the back of a printed book: you look up "VPN" and it tells you which pages mention it.

Most modern keyword engines use a scoring formula called **BM25**. In plain English, BM25 gives a document a higher score when:

- it contains your words many times (but with diminishing returns — the 50th mention adds little), and
- your words are *rare* across the whole collection (the word "the" is worthless; "ERR-4127" is gold), and
- the document is not just long and wordy.

**Keyword search is still excellent at:**

- Exact codes, product names, ticket IDs, error numbers, part numbers, people's names.
- Legal or compliance searches where the exact phrase matters.
- Being cheap, fast, explainable, and mature (decades of engineering behind it).

**Where it breaks:**

- **Synonyms:** "car" vs. "automobile", "VPN" vs. "remote access".
- **Paraphrases:** whole sentences that mean the same thing in different words.
- **Other languages:** a French document will not match an English question.
- **Questions, not keywords:** people now type full questions — especially to AI assistants.

## 1.3 How semantic (vector) search works

**Semantic search** looks for documents with a similar *meaning*, even when the words differ.

It works in two steps:

1. An **embedding model** turns each piece of text into a list of numbers called a **vector** (Chapter 2 explains this gently). Texts with similar meaning get similar numbers — like two houses on the same street having similar GPS coordinates.
2. When a question arrives, it is turned into a vector too, and the system finds the stored vectors that are **closest** to it. A special index (Chapter 3) makes this fast even with millions of items.

**Semantic search is great at:** synonyms, paraphrases, natural-language questions, cross-language matching, and "find things like this one."

**Where it breaks:**

- **Exact identifiers:** "ERR-4127" and "ERR-4172" look almost identical to an embedding model, but they are different errors.
- **Rare jargon** the model never learned.
- **Explainability:** it is harder to say *why* a result was returned.
- **Cost:** you pay to create embeddings and to store and serve the index.

## 1.4 Hybrid search: the practical default

**Hybrid search** runs keyword search and vector search *at the same time*, then merges the two result lists. A common merging method is **Reciprocal Rank Fusion (RRF)**: a document that ranks well in *either* list floats up, and one that ranks well in *both* floats to the top.

Many systems then add a **reranker** — a slower but smarter model that re-reads the top ~50 results next to the question and re-orders them. Think of it as a first-round screening interview (fast search) followed by a final interview (reranker) for the short list only.

![Keyword vs semantic vs hybrid search](../assets/images/01-keyword-vs-semantic-hybrid.png)

*Figure 1.1 — The same question through three kinds of search (original illustration).*

## 1.5 Where RAG fits in

**RAG (Retrieval-Augmented Generation)** means: *first find the right documents, then let a large language model (LLM) write an answer using only those documents.* It is like an open-book exam — the model gets to look things up instead of answering from memory.

RAG is the main reason companies suddenly care about vector search. But notice the order: **retrieval comes first**. If retrieval brings back the wrong pages, the smartest model in the world will write a confident, wrong answer. That is why most of this book is about the *retrieval and data layer*, not about prompts.

## 1.6 Quick comparison

| | Keyword (BM25) | Semantic (vector) | Hybrid + rerank |
|---|---|---|---|
| Finds exact codes & names | Excellent | Weak | Excellent |
| Understands synonyms & questions | Weak | Excellent | Excellent |
| Explainable results | High | Low | Medium |
| Extra infrastructure | Low | Medium | Medium–High |
| Typical role | Baseline, compliance search | Discovery, Q&A | **Default for production RAG** |

## 1.7 Takeaways for architects

- **Do not throw away keyword search.** In real enterprise data (tickets, part numbers, contracts), exact matches matter a lot.
- **Treat hybrid + reranking as the default** for anything user-facing, and prove otherwise with measurements (Chapter 5).
- **Retrieval quality is the ceiling of answer quality** in any RAG system.
- **Security is part of retrieval.** A search that returns a document the user is not allowed to see is a data leak, even if the LLM "only summarizes" it (Chapters 4 and 12).

## 1.8 Check yourself

1. Why might "ERR-4127" be a bad fit for vector-only search?
2. In your own words, what does a reranker add on top of hybrid search?
3. Why does RAG make retrieval quality *more* important, not less?

---
[Back to Table of Contents](../README.md) · Next: [Chapter 2 — Embeddings, Vectors and Similarity Made Simple](ch02-embeddings-vectors-made-simple.md)
