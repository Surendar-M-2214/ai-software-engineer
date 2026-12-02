# 📚 Flagship Project 2: Enterprise RAG Knowledge Assistant

**Category:** Applied AI / RAG Engineering / Vector Search  
**Goal:** Build a production-grade Retrieval-Augmented Generation system capable of processing heterogeneous enterprise documents (PDFs, Markdown, CSVs, Notion/Google Docs) with hybrid search, reranking, source citations, and hallucination guardrails.

---

## 🏗️ Architecture & Tech Stack

```
[Documents: PDF, DOCX, CSV] ──► [Ingestion & Chunking Pipeline]
                                           │
                                ┌──────────┴──────────┐
                                ▼                     ▼
                       [Sparse Keyword]      [Dense Vector]
                         (BM25 / SPLADE)     (text-embedding-3)
                                │                     │
                                └──────────┬──────────┘
                                           ▼
                                 [Hybrid Search & RRF]
                                           ▼
                                 [Cross-Encoder Reranker]
                                  (Cohere / BGE-Reranker)
                                           ▼
                                 [Context + Prompt Guard]
                                           ▼
                                 [LLM Synthesis with Citations]
```

---

## 🎯 Key Production Features

1. **Intelligent Chunking:** Semantic or recursive character chunking preserving table markdown and section hierarchies.
2. **Hybrid Search:** Combining dense embeddings (Chroma / Qdrant / pgvector) with BM25 keyword matching using Reciprocal Rank Fusion (RRF).
3. **Cross-Encoder Reranking:** Precision top-k reranking to eliminate context bloat and hallucination.
4. **Citation & Source Grounding:** Strict provenance tracking linking generated facts directly to page numbers and chunk hashes.
5. **Evaluation Suite (RAGAS):** Quantified metrics for Faithfulness, Answer Relevance, and Context Recall.

