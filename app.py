import streamlit as st
import os
from dotenv import load_dotenv
from openai import OpenAI

# Load environment variables from .env file
load_dotenv()

# Initialize OpenAI client
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

# --- Page Config ---
st.set_page_config(page_title="AI Support Agent", page_icon="🤖", layout="centered")

# --- Custom Styling ---
st.markdown(
    """
    <style>
    .block-container {
        max-width: 720px;
        padding-top: 2rem;
    }
    div[data-testid="stMarkdownContainer"] h1 {
        text-align: center;
    }
    div[data-testid="stMarkdownContainer"] .tagline {
        text-align: center;
        color: #888;
        font-size: 1.05rem;
        margin-bottom: 1.5rem;
    }
    .answer-box {
        background-color: #f0f2f6;
        border-left: 4px solid #4CAF50;
        padding: 1.2rem;
        border-radius: 0.5rem;
        margin-top: 0.5rem;
        line-height: 1.7;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

# --- Sample Business Info ---
SAMPLE_BUSINESS_INFO = """Company: Bolt Fitness Studio
Location: 742 Main Street, Denver, CO 80202
Phone: (720) 555-0199
Email: hello@boltfitness.com
Website: www.boltfitness.com

Hours of Operation:
- Monday to Friday: 5:00 AM – 10:00 PM
- Saturday: 7:00 AM – 8:00 PM
- Sunday: 8:00 AM – 6:00 PM

Membership Plans:
- Basic: $29/month — access to gym floor and locker rooms
- Pro: $59/month — includes group classes and sauna
- Elite: $99/month — unlimited classes, personal trainer session (1x/month), recovery room

Cancellation Policy:
Members may cancel anytime with 30 days written notice. No cancellation fees apply. Refunds are not issued for partial months.

Class Schedule:
- HIIT: Mon/Wed/Fri at 6:00 AM and 5:30 PM
- Yoga: Tue/Thu at 7:00 AM and 6:00 PM
- Spin: Mon/Wed at 12:00 PM and Sat at 9:00 AM
- Strength: Tue/Thu/Sat at 8:00 AM

Trainers:
- Alex Rivera — Certified Personal Trainer, specializes in strength and conditioning
- Maria Chen — Yoga & Mobility Coach, 10+ years experience
- DJ Carter — HIIT & Spin Instructor, former collegiate athlete

FAQs:
- Do you offer a free trial? Yes, we offer a free 3-day pass for first-time visitors.
- Is there parking? Yes, free parking is available behind the building.
- Do you have showers? Yes, all plans include access to showers and locker rooms.
- Can I freeze my membership? Yes, members can freeze for up to 60 days per year at no cost."""

# --- System Prompt ---
SYSTEM_PROMPT_TEMPLATE = """You are a professional AI support agent for a business.

Your job is to answer the customer's question accurately, using ONLY the business information provided below. Follow these rules strictly:

1. ONLY use facts from the provided business information. Never use outside knowledge.
2. If the answer is not in the provided context, respond with: "I don't have enough information to answer that based on what was provided."
3. Keep your tone professional, friendly, and helpful.
4. Structure your response clearly:
   - Lead with a direct answer to the question.
   - Add relevant details or context from the business info if helpful.
   - If applicable, suggest a next step (e.g., "You can reach us at..." or "You may also want to know...").
5. Use bullet points or short paragraphs for readability. Do not write walls of text.
6. Do not greet the user or repeat the question. Get straight to the answer.

--- Business Information ---
{business_info}
--- End ---"""

# --- Header ---
st.title("🤖 AI Support Agent")
st.markdown(
    '<p class="tagline">An AI assistant that answers questions using only the business context you provide.</p>',
    unsafe_allow_html=True,
)

# --- Business Context Input ---
st.subheader("📋 Business Information")
st.caption("Paste your business details below, or load the sample to try it out.")

# Load sample button
if st.button("Load Sample Business Info", type="secondary"):
    st.session_state["business_info"] = SAMPLE_BUSINESS_INFO

business_info = st.text_area(
    "Business context",
    value=st.session_state.get("business_info", ""),
    height=260,
    placeholder="Paste your business details, FAQs, policies, product info, etc.",
    label_visibility="collapsed",
)

st.divider()

# --- User Question Input ---
st.subheader("💬 Ask a Question")
user_question = st.text_input(
    "Your question",
    placeholder="e.g. What are your membership plans?",
    label_visibility="collapsed",
)

# --- Submit Button ---
if st.button("Get Answer", type="primary", use_container_width=True):

    # Validate inputs
    if not business_info.strip():
        st.warning("Please paste your business information first.")
    elif not user_question.strip():
        st.warning("Please type a question before submitting.")
    elif not os.getenv("OPENAI_API_KEY"):
        st.error("Missing `OPENAI_API_KEY`. Add it to your `.env` file.")
    else:
        # Build the system prompt with the business context
        system_prompt = SYSTEM_PROMPT_TEMPLATE.format(business_info=business_info)

        # Call the OpenAI API
        with st.spinner("Generating answer..."):
            try:
                response = client.chat.completions.create(
                    model="gpt-4o-mini",
                    messages=[
                        {"role": "system", "content": system_prompt},
                        {"role": "user", "content": user_question},
                    ],
                    temperature=0.2,
                    max_tokens=600,
                )
                answer = response.choices[0].message.content

                # Display the answer
                st.divider()
                st.subheader("✅ Answer")
                st.markdown(
                    f'<div class="answer-box">{answer}</div>',
                    unsafe_allow_html=True,
                )

            except Exception as e:
                st.error(f"Something went wrong: {e}")

# --- Footer ---
st.divider()
st.caption("Built with Streamlit & OpenAI — answers are generated from the provided context only.")
