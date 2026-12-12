# Chapter 2 — Embeddings, Vectors and Similarity Made Simple

> **In one sentence:** An embedding is a list of numbers that captures what a piece of content *means*, so a computer can measure "how similar" two things are.

## 2.1 What is a vector?

A **vector** is just an ordered list of numbers, like `[0.12, -0.80, 0.33, ...]`.

Think of a map. Every city has two numbers: latitude and longitude. Cities that are close on the map have similar numbers. A vector is the same idea, except instead of 2 numbers it might have 384, 768, 1,536 or 3,072 numbers (we call that count the **dimensions**). We cannot picture 1,536 dimensions, but the math of "closeness" works exactly the same way.

## 2.2 What is an embedding?

An **embedding** is a vector created by an AI model (an **embedding model**) from some content — a sentence, a paragraph, an image, a product record.

The model was trained on huge amounts of data so that:

- "How do I reset my VPN?" and "Re-authenticating remote access" end up **close together**, and
- "How do I reset my VPN?" and "Quarterly revenue grew 8%" end up **far apart**.

> **Everyday example:** a music app places songs on a hidden "taste map". Songs you like cluster together, so the app can recommend nearby songs. Embeddings build that kind of map for text, images, and more.

## 2.3 Measuring similarity (distance metrics)

Once everything is a vector, "similar" becomes "close". There are three common ways to measure closeness:

| Metric | Plain-English meaning | When it is used |
|---|---|---|
| **Cosine similarity** | Do the two arrows point in the same *direction*? (Ignores length.) | Most text embedding models. Safe default. |
| **Dot product** | Direction *and* length together. Same as cosine when vectors are normalized (length = 1). | Models that recommend it; often slightly faster. |
| **Euclidean (L2) distance** | Straight-line distance between two points, like a ruler on a map. | Some image and classic ML models. |

**Rule of thumb:** use the metric your embedding model's documentation recommends. Mixing them up silently lowers quality.

## 2.4 Choosing an embedding model — the practical questions

You do not need the "best model on the leaderboard". You need the model that is good enough on **your** data, at **your** cost, under **your** rules.

| Question | Why it matters |
|---|---|
| **Hosted API or self-hosted?** | Hosted (e.g., models in Microsoft Foundry, Amazon Bedrock, Google Vertex AI, or vendors such as OpenAI, Cohere, Voyage) is easy. Self-hosted open models keep data in your network and avoid per-call fees, but you run GPUs/CPUs. |
| **How many dimensions?** | More dimensions can mean better quality but more storage and RAM. 1,536 floats ≈ 6 KB per vector before compression. |
| **Language and domain** | A general English model may struggle with legal, medical, code, or multilingual content. Test it. |
| **Max input length** | Long inputs get cut off (truncated). This affects how you chunk documents. |
| **Licence and data terms** | Check commercial-use rights and whether the provider stores your data. |
| **Can it shrink?** | Some newer models let you keep only the first N dimensions with small quality loss (often called *Matryoshka* embeddings), which saves storage. |

> **Golden rule:** every vector in one index must come from the **same model and version**. Changing the model means **re-embedding everything**. Plan for it from day one (Chapter 18).

## 2.5 Chunking: cutting documents into searchable pieces

We rarely embed a whole 80-page PDF as one vector — its meaning would be a blurry average. Instead we cut it into **chunks** (for example, a few paragraphs each) and embed each chunk.

| Chunking approach | How it works | Good for | Watch out |
|---|---|---|---|
| **Fixed size** | Every N **tokens** (a token is a small piece of text, roughly three-quarters of an English word), with some overlap | Quick start | Splits sentences and tables awkwardly |
| **Structure-aware** | Split by headings, sections, list items, table rows | Manuals, policies, wikis | Needs a decent document parser |
| **Semantic** | Split where the topic changes | Long free-form text | Slower, harder to debug |
| **Parent–child** | Search small chunks, but return the bigger parent section to the LLM | RAG answers that need context | More storage and logic |

**Always keep metadata with each chunk:** source document ID, title, section, page, date, owner, **who is allowed to see it** (security groups), language, and the embedding model version. Metadata powers filters, citations, and security (Chapter 4).

## 2.6 Beyond plain text

- **Sparse vectors:** lists that are mostly zeros, with one slot per word. They behave like smart keyword search and are used in hybrid setups (for example BM25-style scoring or *learned sparse* models such as SPLADE, which learn which words matter). Normal embeddings, where every slot holds a number, are called **dense** vectors.
- **Multi-vector / late interaction:** keep one vector per *token* (roughly, per word piece) instead of one per chunk. It is more accurate on hard queries but uses much more storage (Vespa and some vector DBs support it).
- **Multimodal embeddings:** text and images in the same "map", so a text question can find a photo or diagram.

## 2.7 Takeaways for architects

- Pick the embedding model by **testing on your own questions** (Chapter 5), not by leaderboard alone.
- **Model version is part of your data schema.** Store it on every row.
- **Chunking and metadata usually matter more than which vector database you pick.**
- Budget for **re-embedding**: models improve every few months.

## 2.8 Check yourself

1. Why should every vector in one index come from the same model?
2. What metadata would you store with each chunk in your own company's documents?
3. When would you return a "parent" section instead of the small chunk that matched?

---
[Back to Table of Contents](../README.md) · Previous: [Chapter 1](ch01-why-traditional-search-breaks.md) · Next: [Chapter 3 — How Vector Indexes Work](ch03-vector-indexes-without-heavy-math.md)
