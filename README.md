# AI Support Agent

A simple AI-powered support assistant that answers questions based only on the business information you provide. Built with Python, Streamlit, and the OpenAI API.

## Overview

Paste your business details (FAQs, policies, product info, etc.) into the app, ask a question, and get an accurate answer grounded only in what you provided. The agent will not hallucinate or use outside knowledge.

## Setup

### 1. Clone the repository

```bash
git clone https://github.com/sebasfaj4/ai-support-agent.git
cd ai-support-agent
```

### 2. Create a virtual environment (recommended)

```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Set up your API key

Copy the example env file and add your OpenAI API key:

```bash
cp .env.example .env
```

Open `.env` and replace `your_api_key_here` with your actual key:

```
OPENAI_API_KEY=sk-...
```

### 5. Run the app

```bash
streamlit run app.py
```

The app will open in your browser at `http://localhost:8501`.

## Usage

1. Paste your business information into the text area
2. Type a question in the input field
3. Click **Get Answer**
4. The AI responds using only the context you provided

## Project Structure

```
ai-support-agent/
├── app.py              # Main Streamlit application
├── requirements.txt    # Python dependencies
├── .env.example        # Environment variable template
├── .env                # Your API key (not tracked by git)
└── README.md           # Project documentation
```
