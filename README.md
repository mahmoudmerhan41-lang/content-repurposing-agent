# Content Repurposing Agent

Turns one long script or article into a hook, short captions, a thread outline, and hashtags — tuned for short-form Arabic/English creators.

Built by **Merhan Mahmoud** — Agentic AI Engineer (Python, LangChain, RAG, n8n, OpenAI API), based in 6th of October, Egypt.

## Features
- Hook extraction from the strongest opening claim
- Caption variants (short, question, educational)
- Thread outline split by idea, not by character count
- Hashtag suggestions from detected topics
- Built for creators shipping daily short-form content

## Run the demo
```bash
python3 app.py
```

## Run the tests
```bash
python3 -m pytest tests/ -q
```

## Design notes
- **Offline-first:** the demo runs with the Python standard library only, so anyone can clone and run it in seconds. Production swaps (LLM, APIs, databases) are isolated behind small functions.
- **Explainable:** outputs carry scores, reasons, or citations instead of opaque answers.
- **Human in the loop:** risky or low-confidence cases are flagged for a person rather than silently automated.

## Tech
Python 3.10+ · standard library · pytest-compatible tests
