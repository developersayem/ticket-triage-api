# Support Ticket Triage API

An AI-powered FastAPI service that classifies raw support emails into structured, routed JSON tickets in under 3 seconds. Built with **Pydantic**, **structured outputs**, **few-shot persona prompting**, **SQLite**, and a **swappable LLM provider** (OpenAI, Gemini, or local Ollama).

## Problem Statement

A small SaaS team receives 300–500 support emails daily. Manual reading, categorizing, prioritizing, and routing takes ~2 hours every day, causing urgent issues (outages, billing failures) to sit in the queue. This API automates triage while masking customer PII before logging.

## Features

- **`POST /triage`** — Accepts an email `subject` and `body`, masks PII, classifies via LLM, validates against a Pydantic schema, logs to SQLite, and returns structured routing data.
- **`GET /stats`** — Returns ticket counts grouped by `category` and `priority`.
- **Persona + Few-Shot Prompting** — Guides consistent classification across edge cases.
- **Retry & Fallback** — Retries invalid LLM output up to 2 times before falling back to `category="other"` flagged for human review.
- **PII Masking** — Strips email addresses and phone numbers before persisting requests/results to SQLite.
- **Swappable LLM Providers** — Switch seamlessly between OpenAI, Google Gemini, or local Ollama via environment variables.
- **Containerized** — Ready to run with Docker.

## Tech Stack

- **Framework:** FastAPI + Uvicorn
- **Validation:** Pydantic v2
- **LLM Providers:** OpenAI API / Google Gemini API / Ollama (local)
- **Database:** SQLite
- **Deployment:** Docker

## Project Structure

```text
ticket-triage-api/
├── app/
│   ├── main.py          # FastAPI routes (POST /triage, GET /stats)
│   ├── schemas.py       # Pydantic request/response & validation models
│   ├── prompt.py        # Persona system prompt + few-shot examples
│   ├── provider.py      # OpenAI / Gemini / Ollama adapter
│   ├── privacy.py       # Regex PII masking (emails, phone numbers)
│   └── db.py            # SQLite logging and stats aggregation
├── eval/
│   ├── evaluate.py      # Accuracy, P1 recall & p95 latency script
│   └── dataset.json     # 50 hand-labelled evaluation emails
├── requirements.txt
├── .env.example
├── Dockerfile
└── README.md
```
