# 🌸 Preety Phool Flowers — Day 6

AI Agents Workshop | Level 3 — Workflows, Planning and LangGraph

## Overview

A tool-enabled AI chatbot for Preety Phool Flowers that classifies customer messages and routes them to a focused FAQ agent, an order agent, or a general greeting handler. The project follows the trainer's LangGraph approach using ChatGroq, ToolNode and conditional edges.

Business website: https://preety-phool-flowers.vercel.app/

## Features

- Structured intent classification: `faq`, `order`, `other`.
- Separate FAQ and order agents with restricted tool sets.
- Shared state using TypedDict and conditional routing using StateGraph.
- Graph visualization and streamed execution updates.
- Six routing test cases, including Telugu-English input.
- Interactive customer message input.
- Local demo order logging in `demo_orders.jsonl`.

## Workflow

```mermaid
flowchart TD
    A([START]) --> B{Classify intent}
    B -->|faq| C[FAQ Agent]
    B -->|order| D[Order Agent]
    B -->|other| E[General reply]
    C --> F([END])
    D --> F
    E --> F
```

## Technologies

Python, Google Colab, LangGraph, LangChain, LangSmith (installed dependency), Groq API, `openai/gpt-oss-120b`, Pydantic.

## Tools

| Tool | Purpose |
| --- | --- |
| `get_price` | Look up a demo product price |
| `search_faq` | Return the stored FAQ reference information |
| `is_open` | Return the stored opening-hours information |
| `log_order` | Save a local demo request after validating required details |

## How to run

1. Open [Google Colab](https://colab.research.google.com/).
2. Upload `PreetyPhool_Day6.ipynb`.
3. Obtain a Groq API key from https://console.groq.com/keys.
4. Open Colab Secrets (key icon), create a secret named `GROQ_API_KEY`, paste your key, and enable notebook access.
5. Select Runtime → Run all. The first cell installs dependencies.
6. Review the workflow diagram and routing test results, then enter a custom message when prompted.
7. Save the notebook with the actual outputs before submission.

Never commit your API key or real customer details to GitHub.

## Test cases

| Customer message | Expected intent |
| --- | --- |
| What is the price of a rose bouquet? | faq |
| I am Ravi. Book 2 rose bouquets for 24 December 2026. | order |
| Good morning! | other |
| Flowers delivery chesthara? | faq |
| Can you make a bouquet by tomorrow? | faq |
| I want to order flowers. | order |

These are expected classifications, not recorded live results. The notebook prints PASS or CHECK after each test.

## Day 6 assignment

- Draw the workflow on paper with a decision diamond.
- Define the shared state and structured intent classifier.
- Build the four nodes and conditional routing edge.
- Compare the generated graph with the paper drawing.
- Test each branch and save the streamed outputs.

## Project files

```text
PreetyPhool_Day6/
├── PreetyPhool_Day6.ipynb
└── README.md
```

## Limitations and next steps

Prices and FAQ policies are unverified demo placeholders. Replace them with verified Day 5 business data before use. The current FAQ tool returns a stored dictionary; it is not a vector-based RAG retriever. Orders are logged locally as demo requests and are not sent to the live website. Each message is independent; conversation memory and owner approval are Day 7 topics. Live API execution requires a valid Groq key and available model. The graph image uses an online rendering service; the notebook falls back to Mermaid text if rendering fails.
