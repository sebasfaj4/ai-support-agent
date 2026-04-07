# 🤖 AI Support Agent

An AI-powered support assistant that answers customer questions using **only** the business information you provide. No hallucination, no outside knowledge — just accurate, grounded answers.

Built with **Python**, **Streamlit**, and the **OpenAI API**.

![Python](https://img.shields.io/badge/Python-3.9+-blue?logo=python&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-1.x-FF4B4B?logo=streamlit&logoColor=white)
![OpenAI](https://img.shields.io/badge/OpenAI-API-412991?logo=openai&logoColor=white)
![License](https://img.shields.io/badge/License-MIT-green)

---

## What It Does

1. You paste your business information (FAQs, policies, product details, hours, etc.)
2. You ask a question
3. The AI answers using **only** the context you provided
4. If the answer isn't in the context, it says so clearly

This is a clean MVP that demonstrates how businesses can use LLMs for grounded, context-aware customer support — without fine-tuning or complex infrastructure.

---

## Demo

| Step | Screenshot Description |
|------|----------------------|
| 1 | Paste business info or click **Load Sample** |
| 2 | Type a customer question |
| 3 | Get a structured, accurate answer |

> Add screenshots to a `/screenshots` folder and reference them here to make this section visual.

---

## Tech Stack

| Tool | Purpose |
|------|---------|
| Python | Core language |
| Streamlit | Frontend UI |
| OpenAI API | LLM for generating answers |
| python-dotenv | Environment variable management |

---

## Getting Started

### Prerequisites

- Python 3.9+
- An [OpenAI API key](https://platform.openai.com/api-keys)

### 1. Clone the repo

```bash
git clone https://github.com/sebasfaj4/ai-support-agent.git
cd ai-support-agent
```

### 2. Create a virtual environment

```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Set up your API key

```bash
cp .env.example .env
```

Open `.env` and add your key:

```
OPENAI_API_KEY=sk-your-key-here
```

### 5. Run the app

```bash
streamlit run app.py
```

The app opens at **http://localhost:8501**.

---

## Example

**Business info provided:**
> Bolt Fitness Studio offers three plans: Basic ($29/mo), Pro ($59/mo), and Elite ($99/mo). Free 3-day trial for first-time visitors. Open Mon–Fri 5AM–10PM.

**Question:** *What membership plans do you offer?*

**Answer:**
> Bolt Fitness Studio offers three membership plans:
> - **Basic** — $29/month: access to gym floor and locker rooms
> - **Pro** — $59/month: includes group classes and sauna
> - **Elite** — $99/month: unlimited classes, 1 personal trainer session per month, recovery room

---

## Project Structure

```
ai-support-agent/
├── app.py              # Main Streamlit application
├── requirements.txt    # Python dependencies
├── .env.example        # Environment variable template
├── .env                # Your API key (git-ignored)
├── .gitignore          # Files excluded from version control
└── README.md           # Documentation
```

---

## Key Features

- **Context-only answers** — the model never uses outside knowledge
- **Structured responses** — answers are clear, scannable, and actionable
- **Sample data included** — click one button to load a test business and start asking questions
- **Input validation** — handles empty fields and missing API keys gracefully
- **Clean UI** — minimal, focused layout with custom styling

---

## Future Improvements

- [ ] Chat history with multi-turn conversation
- [ ] Upload business docs (PDF, DOCX) instead of pasting text
- [ ] Multiple AI model support (Claude, Gemini)
- [ ] Deploy to Streamlit Cloud
- [ ] Token usage tracking and cost display

---

## License

MIT — free to use, modify, and distribute.
