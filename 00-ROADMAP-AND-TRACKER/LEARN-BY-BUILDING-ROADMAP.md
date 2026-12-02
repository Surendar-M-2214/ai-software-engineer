# 🗺️ Learn-by-Building 90-Day Mastermind Roadmap

**Objective:** Learn modern Computer Science, Python, and DSA through hands-on mini-projects, building the engineering muscle required to deliver your final end-to-end AI system and land an international remote engineering role (**₹20–35+ LPA / $30–$100/hr**).

---

## 📅 Roadmap Overview

| Milestone | Timeframe | Core Tech & DSA Focus | Real-World Mini Project |
| :--- | :--- | :--- | :--- |
| **Milestone 1** | Days 1–14 | Python Core, Memory, Hash Maps, Two Pointers | High-Speed Webhook Log Aggregator & Deduplicator |
| **Milestone 2** | Days 15–28 | Stacks, Queues, Linked Lists, AsyncIO, HTTP APIs | Concurrent Rate-Limited API Engine & Action Replay |
| **Milestone 3** | Days 29–45 | Trees, Graphs, FastAPI, PostgreSQL (asyncpg) | Enterprise Org-Chart & Role-Based Access Control API |
| **Milestone 4** | Days 46–60 | Heaps, Redis Caching, Docker, System Design | Distributed Priority Task Worker with Redis Cache |
| **Milestone 5** | Days 61–75 | Applied AI, Vector DBs, Hybrid RAG, Tool-Calling Agents | Enterprise Semantic Doc Search & Action Agent |
| **Milestone 6** | Days 76–90 | Your Final End-to-End AI System + International Job Blitz | Full Stack Production Deployment & Offer Closing |

---

## 📌 Milestone 1 Details (Days 1–14): Python Core & Hash Maps

### Topics to Master:
1. Python primitive & composite data structures: `list`, `dict`, `set`, `tuple`, `str`.
2. Memory model: Value vs. Reference, mutability, shallow vs. deep copy.
3. List comprehensions, dictionary comprehensions, lambda functions, `sorted()` with custom keys.
4. Collections module: `Counter`, `defaultdict`, `namedtuple`.

### Target DSA Problems (Blind 75):
- [ ] LeetCode 217: Contains Duplicate (Hash Set)
- [ ] LeetCode 242: Valid Anagram (Hash Map / Counter)
- [ ] LeetCode 1: Two Sum (Hash Map complement lookup)
- [ ] LeetCode 49: Group Anagrams (Categorization by sorted key / frequency array)
- [ ] LeetCode 125: Valid Palindrome (Two Pointers)
- [ ] LeetCode 121: Best Time to Buy and Sell Stock (Sliding Window / Min Tracking)

### 🛠️ Mini Project 1 Spec:
- **Directory:** `02-DSA-AND-CORE-CS/mini-projects/01-log-aggregator`
- **Goal:** Ingest 50,000 JSON lines simulating incoming CRM webhooks, filter duplicates in O(1) time using Sets, count events by tenant using `Counter`, and output top 5 most active users.

