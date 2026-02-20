# Autonomous Customer Support Agent (CrewAI + ChromaDB)

## Overview

This project implements a **Telecom-Grade Autonomous Customer Support Agent** using a multi-agent architecture powered by CrewAI and Retrieval-Augmented Generation (RAG).

The system simulates a real-world telecom AI support workflow including:

- Intent classification
- Knowledge base retrieval (Hybrid RAG)
- Specialist routing (Billing / Technical / Retention)
- Compliance validation
- Intelligent escalation

#  System Architecture

## High-Level Flow

```
Customer Message
        ↓
Triage Agent (Intent + Confidence)
        ↓
Knowledge Base Retrieval (ChromaDB + Metadata Filtering)
        ↓
Specialist Agent (Billing / Technical / Retention)
        ↓
Compliance Agent
        ↓
Escalation (if needed)
```

#  Core Features

## 1 Intent Classification
The triage agent classifies customer messages into:

- billing
- technical_support
- cancellation
- retention
- general

Returns structured JSON with a confidence score.

---

## 2 Hybrid RAG (Retrieval-Augmented Generation)

The system uses:

- Recursive text chunking
- OpenAI embeddings
- ChromaDB vector storage
- Metadata filtering (language, service, category)
- Fallback global similarity search