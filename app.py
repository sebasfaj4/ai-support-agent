"""
AI Support Agent — A context-grounded business support assistant.
Answers customer questions using only the business information provided.
"""

import os

import streamlit as st
from dotenv import load_dotenv
from openai import AuthenticationError, OpenAI, RateLimitError

from config import (
    DEFAULT_MODEL,
    DEFAULT_TEMPERATURE,
    MAX_TOKENS,
    MODEL_OPTIONS,
    SAMPLE_BUSINESS_INFO,
    SYSTEM_PROMPT,
)

load_dotenv()


def get_client() -> OpenAI:
    """Initialize and return the OpenAI client."""
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        st.error("**Missing API key.** Add `OPENAI_API_KEY` to your `.env` file.")
        st.stop()
    return OpenAI(api_key=api_key)


def stream_response(
    client: OpenAI,
    model: str,
    temperature: float,
    business_info: str,
    question: str,
):
    """Stream a grounded answer from the LLM."""
    system_prompt = SYSTEM_PROMPT.format(business_info=business_info)

    stream = client.chat.completions.create(
        model=model,
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": question},
        ],
        temperature=temperature,
        max_tokens=MAX_TOKENS,
        stream=True,
    )

    for chunk in stream:
        token = chunk.choices[0].delta.content
        if token:
            yield token


# ── Page Config ──────────────────────────────────────────────
st.set_page_config(
    page_title="AI Support Agent",
    page_icon="🤖",
    layout="centered",
)

st.markdown(
    """
    <style>
    .block-container { max-width: 740px; padding-top: 2rem; }
    h1 { text-align: center; }
    .tagline {
        text-align: center; color: #888;
        font-size: 1.05rem; margin-bottom: 0.5rem;
    }
    .answer-container {
        background: #f8f9fb; border-left: 4px solid #4CAF50;
        padding: 1.25rem 1.5rem; border-radius: 0.5rem;
        margin-top: 0.75rem; line-height: 1.75;
    }
    .footer { text-align: center; color: #aaa; font-size: 0.82rem; margin-top: 2rem; }
    </style>
    """,
    unsafe_allow_html=True,
)

# ── Sidebar ──────────────────────────────────────────────────
with st.sidebar:
    st.header("Settings")

    selected_model = st.selectbox(
        "Model",
        options=list(MODEL_OPTIONS.keys()),
        format_func=lambda k: MODEL_OPTIONS[k],
        index=list(MODEL_OPTIONS.keys()).index(DEFAULT_MODEL),
    )

    temperature = st.slider(
        "Temperature",
        min_value=0.0,
        max_value=1.0,
        value=DEFAULT_TEMPERATURE,
        step=0.1,
        help="Lower = more precise and deterministic. Higher = more creative.",
    )

    st.divider()
    st.caption(
        "**How it works**\n\n"
        "The business information you provide is injected into the system prompt "
        "as grounding context. The model is instructed to answer strictly from that "
        "context and refuse when information is missing."
    )

# ── Header ───────────────────────────────────────────────────
st.title("🤖 AI Support Agent")
st.markdown(
    '<p class="tagline">Context-grounded AI assistant — answers only from the business information you provide.</p>',
    unsafe_allow_html=True,
)

# ── Business Context ─────────────────────────────────────────
st.subheader("Business Information")
st.caption("Paste your business details below, or load the built-in sample.")

if st.button("Load Sample Data"):
    st.session_state["business_info"] = SAMPLE_BUSINESS_INFO

business_info = st.text_area(
    "business_info_input",
    value=st.session_state.get("business_info", ""),
    height=260,
    placeholder="Paste business details here — FAQs, policies, hours, pricing, team info, etc.",
    label_visibility="collapsed",
)

st.divider()

# ── Question Input ───────────────────────────────────────────
st.subheader("Ask a Question")

user_question = st.text_input(
    "question_input",
    placeholder="e.g. What membership plans do you offer?",
    label_visibility="collapsed",
)

# ── Generate Answer ──────────────────────────────────────────
if st.button("Get Answer", type="primary", use_container_width=True):
    if not business_info.strip():
        st.warning("Paste your business information above before asking a question.")
    elif not user_question.strip():
        st.warning("Enter a question to get an answer.")
    else:
        client = get_client()

        try:
            st.divider()
            st.subheader("Answer")
            with st.container():
                st.write_stream(
                    stream_response(
                        client=client,
                        model=selected_model,
                        temperature=temperature,
                        business_info=business_info,
                        question=user_question,
                    )
                )

        except AuthenticationError:
            st.error("**Invalid API key.** Check your `.env` file.")
        except RateLimitError:
            st.error("**Rate limit reached.** Wait a moment and try again.")
        except Exception as e:
            st.error(f"**Error:** {e}")

# ── Footer ───────────────────────────────────────────────────
st.markdown(
    '<p class="footer">Built with Streamlit & OpenAI — responses are grounded strictly in the provided context.</p>',
    unsafe_allow_html=True,
)
