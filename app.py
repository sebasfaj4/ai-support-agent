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

# --- Header ---
st.title("🤖 AI Support Agent")
st.markdown("Ask questions and get answers based **only** on the business information you provide below.")
st.divider()

# --- Business Context Input ---
st.subheader("1. Paste your business information")
business_info = st.text_area(
    "Business context",
    height=250,
    placeholder="Paste your business details, FAQs, policies, product info, etc.",
    label_visibility="collapsed",
)

# --- User Question Input ---
st.subheader("2. Ask a question")
user_question = st.text_input(
    "Your question",
    placeholder="e.g. What are your business hours?",
    label_visibility="collapsed",
)

# --- Submit Button ---
if st.button("Get Answer", type="primary", use_container_width=True):

    # Validate inputs
    if not business_info.strip():
        st.warning("Please paste your business information first.")
    elif not user_question.strip():
        st.warning("Please enter a question.")
    elif not os.getenv("OPENAI_API_KEY"):
        st.error("Missing OPENAI_API_KEY. Add it to your .env file.")
    else:
        # Build the prompt
        system_prompt = (
            "You are a professional and concise AI support agent. "
            "Answer the user's question using ONLY the business information provided below. "
            "Do not make up information. Do not use outside knowledge. "
            "If the answer is not found in the provided context, clearly state: "
            "'I don't have enough information to answer that based on what was provided.' "
            "Keep your tone professional, helpful, and business-friendly.\n\n"
            f"--- Business Information ---\n{business_info}\n--- End ---"
        )

        # Call the OpenAI API
        with st.spinner("Thinking..."):
            try:
                response = client.chat.completions.create(
                    model="gpt-4o-mini",
                    messages=[
                        {"role": "system", "content": system_prompt},
                        {"role": "user", "content": user_question},
                    ],
                    temperature=0.3,
                    max_tokens=500,
                )
                answer = response.choices[0].message.content

                # Display the answer
                st.divider()
                st.subheader("Answer")
                st.info(answer)
                st.success("Response generated successfully.")

            except Exception as e:
                st.error(f"Something went wrong: {e}")
