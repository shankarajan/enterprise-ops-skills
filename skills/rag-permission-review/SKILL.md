---
name: rag-permission-review
description: Reviews whether an AI search or RAG system can return documents a user may not read, including permission sync, caching and identity. Use when asked if an assistant can leak internal documents, or to review RAG access control.
---

# RAG permission review

Follow one question from the user to the documents. At each step, ask who the system thinks is asking.

## Before you start

Ask for the ingestion code, the query code and one example of a restricted document. Use test accounts and test documents only.

## Check

1. **Identity at query time.** The signed-in user reaches the search. Flag a single service account that sees everything.
2. **Where filtering happens.** It must be part of the search query. Filtering in the prompt, or after the model has read the text, is a defect.
3. **Permissions at the source.** Check that user, group and deny rules are all copied, including nested groups.
4. **Changes.** Measure how long a removed permission or deleted document stays available.
5. **Pieces and copies.** Chunks, summaries, embeddings, caches and chat history keep the permissions of their source.
6. **Failure.** If the permission lookup fails, the search returns nothing.
7. **Proof.** Tests ask the same questions as users with different access, and expect some refusals.

## Report

Start with a verdict: **Safe for this content**, **Safe for non-sensitive content only** or **Leaks**. For each finding, name the user, the document and the step that failed. Include test cases to add. State which sources were not checked.
