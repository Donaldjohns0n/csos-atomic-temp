# CSOS Invariants (Receipts > Debate)

This repo is part of the CSOS ecosystem and follows the same governing invariants used in the global Translation Pack.

## Single entry point (canonical)

- [Translation Pack (JSONL)](https://donaldjohns0n.github.io/csos/TRANSLATION_PACK_CSOS.jsonl)
- [Context Layers Protocol](https://donaldjohns0n.github.io/csos/CONTEXT_LAYERS_EDGE_INVARIANT_PROTOCOL.md)

## Governing invariants

- **Local receipts win over model prior**
  - If a claim conflicts with local files/logs/snapshots, the local receipt is ground truth.

- **No governing edge without evidence (Tier 0–2)**
  - If evidence is missing: mark the claim/edge **PROVISIONAL** and write a concrete **receipt request**.

- **Hinge-chain alternation (no floating concepts)**
  - Enforce: **CTX_PTR → ATOMIC_CTX → HINGE → ATOMIC_CONCEPT → …**

- **Time is conditional (not a default decision axis)**
  - Only use time when explicitly tagged by the user or live context (deadlines/tokens/rate limits/etc).

- **No destructive cleanup by default**
  - Do not delete logs/temp/caches by default; cleanup must be explicitly approved and receipt-backed.

## Practical rule (process enhancement)

Treat each workflow as a **path through context layers**:

- **Edges** = transitions (extract, link, compress, publish, verify)
- **Invariants** = gates (what transitions are allowed and what evidence is required)


