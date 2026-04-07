# AI Support Agent

A context-grounded AI assistant that answers customer questions using **only** the business information you provide. Built to demonstrate practical applied AI — prompt engineering, grounding, streaming, and clean product UX.

![Python](https://img.shields.io/badge/Python-3.9+-3776AB?logo=python&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-1.32+-FF4B4B?logo=streamlit&logoColor=white)
![OpenAI](https://img.shields.io/badge/OpenAI-API-412991?logo=openai&logoColor=white)
![License](https://img.shields.io/badge/License-MIT-green)

---

## The Problem

Most businesses answer the same customer questions repeatedly — hours, pricing, policies, FAQs. Generic chatbots either hallucinate answers or require expensive fine-tuning to stay accurate.

## The Solution

This app takes a different approach: **context grounding**. The user pastes their business information directly into the app. The LLM is prompted to answer **strictly** from that context — no outside knowledge, no hallucination. If the answer isn't in the provided data, the agent says so clearly.

This is the same pattern used in production RAG systems, simplified to its core to show the concept clearly.

---

## How It Works

```
┌─────────────────────────────────┐
│   User pastes business info     │
│   + asks a question             │
└──────────────┬──────────────────┘
               │
               ▼
┌─────────────────────────────────┐
│   System prompt built with      │
│   business info as grounding    │
│   context + strict instructions │
└──────────────┬──────────────────┘
               │
               ▼
┌─────────────────────────────────┐
│   OpenAI Chat Completions API   │
│   (streaming response)          │
└──────────────┬──────────────────┘
               │
               ▼
┌─────────────────────────────────┐
│   Streamed answer displayed     │
│   in the UI in real time        │
└─────────────────────────────────┘
```

---

## Key Features

- **Context grounding** — the model answers only from the provided business data
- **Hallucination refusal** — if the answer isn't in the context, the agent declines clearly
- **Streaming responses** — tokens stream to the UI in real time for a responsive UX
- **Configurable settings** — model selection and temperature control via sidebar
- **Sample data included** — one-click demo with a fictional business (Bolt Fitness Studio)
- **Separated concerns** — config, prompts, and sample data live in `config.py`; app logic in `app.py`
- **Specific error handling** — catches authentication, rate limit, and general API errors independently

---

## Design Decisions

| Decision | Reasoning |
|----------|-----------|
| Context in system prompt (not RAG) | Keeps the MVP simple and dependency-free while demonstrating the same grounding principle |
| Streaming enabled | Real-time token output improves perceived performance and matches production chat UX |
| Temperature default 0.2 | Low temperature reduces creative drift, prioritizing factual accuracy |
| Prompt uses explicit refusal instruction | Prevents the model from guessing when context is insufficient |
| Config separated from app logic | Clean architecture — easy to extend, test, or swap components |

---

## Tech Stack

| Component | Tool | Why |
|-----------|------|-----|
| Language | Python 3.9+ | Industry standard for AI/ML applications |
| UI | Streamlit | Rapid prototyping with minimal frontend code |
| LLM | OpenAI Chat Completions API | Reliable, well-documented, supports streaming |
| Config | python-dotenv | Secure API key management via environment variables |

---

## Getting Started

### Prerequisites

- Python 3.9+
- An [OpenAI API key](https://platform.openai.com/api-keys)

### Setup

```bash
# Clone
git clone https://github.com/sebasfaj4/ai-support-agent.git
cd ai-support-agent

# Virtual environment
python3 -m venv venv
source venv/bin/activate

# Dependencies
pip install -r requirements.txt

# API key
cp .env.example .env
# Open .env and add your OpenAI API key

# Run
streamlit run app.py
```

The app opens at **http://localhost:8501**.

---

## Example

**Context provided:**
> Bolt Fitness Studio — Basic ($29/mo), Pro ($59/mo), Elite ($99/mo). Free 3-day trial. Open Mon–Fri 5 AM–10 PM.

**Question:** *What plans do you offer and is there a free trial?*

**Answer:**
> Bolt Fitness Studio offers three membership plans:
> - **Basic** — $29/month: gym floor and locker room access
> - **Pro** — $59/month: group classes and sauna included
> - **Elite** — $99/month: unlimited classes, 1 personal trainer session/month, recovery room
>
> Yes, first-time visitors can try a **free 3-day pass** before committing to a plan.

---

## Project Structure

```
ai-support-agent/
├── app.py              # Streamlit application and UI logic
├── config.py           # Prompt templates, model settings, sample data
├── requirements.txt    # Pinned Python dependencies
├── .env.example        # Environment variable template
├── .gitignore          # Git ignore rules
└── README.md           # Documentation
```

---

## Real Use Case

This tool can be used by:
- **Customer support teams** answering repetitive questions at scale
- **Sales teams** responding to inbound leads with accurate product info
- **Internal knowledge assistants** for onboarding or HR policy lookups
- **Small businesses** automating FAQs without building a full chatbot

**Example:** A clinic can paste its services, pricing, and policies, and instantly answer patient questions without manual responses.

---

## Business Impact

- Reduces repetitive customer support workload
- Improves response consistency and accuracy
- Eliminates hallucinated answers by grounding responses in business data
- Enables non-technical teams to leverage AI instantly

---

## Why This Project Matters

This project demonstrates core skills required for applied AI engineering roles:

- **Prompt engineering** — structured system prompts with explicit grounding and refusal rules
- **User-facing AI applications** — clean, production-style UI with streaming responses
- **LLM API integration** — OpenAI Chat Completions with configurable model and temperature
- **Hallucination prevention** — context-grounded architecture that refuses when data is missing
- **Software engineering fundamentals** — separated concerns, error handling, type hints, clean project structure

These are the same patterns used in production AI systems at companies building customer-facing LLM applications.

---

## Roadmap

- [ ] Multi-turn conversation with chat history
- [ ] Document upload (PDF/DOCX) with text extraction
- [ ] RAG pipeline with vector embeddings for large knowledge bases
- [ ] Multi-model support (Claude, Gemini)
- [ ] Token usage tracking and cost estimation
- [ ] Deployment to Streamlit Cloud

---

## License

MIT
