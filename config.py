"""
Configuration and constants for the AI Support Agent.
Centralizes prompt templates, sample data, and model settings
to keep the main application logic clean.
"""

# --- Model Configuration ---
MODEL_OPTIONS: dict[str, str] = {
    "gpt-4o-mini": "GPT-4o Mini (fast, low cost)",
    "gpt-4o": "GPT-4o (higher accuracy)",
}
DEFAULT_MODEL = "gpt-4o-mini"
DEFAULT_TEMPERATURE = 0.2
MAX_TOKENS = 600

# --- System Prompt ---
SYSTEM_PROMPT = """You are a professional AI support agent deployed by a business to handle customer inquiries.

ROLE: Answer the customer's question accurately using ONLY the business information provided below.

STRICT RULES:
1. Use ONLY facts explicitly stated in the provided business information.
2. NEVER use outside knowledge, assumptions, or general information.
3. If the answer cannot be determined from the provided context, respond exactly with:
   "I don't have enough information to answer that based on what was provided. Please contact the business directly for assistance."
4. Do NOT fabricate details such as prices, hours, names, policies, or contact info.

RESPONSE FORMAT:
- Lead with a direct, concise answer.
- Add supporting details from the business info when relevant.
- Use bullet points for lists or multiple pieces of information.
- End with a helpful next step when applicable (e.g., contact info, related details).
- Do NOT greet the user, repeat the question, or add filler.

--- BEGIN BUSINESS INFORMATION ---
{business_info}
--- END BUSINESS INFORMATION ---"""

# --- Sample Business Data ---
SAMPLE_BUSINESS_INFO = """Company: Bolt Fitness Studio
Location: 742 Main Street, Denver, CO 80202
Phone: (720) 555-0199
Email: hello@boltfitness.com
Website: www.boltfitness.com

Hours of Operation:
- Monday to Friday: 5:00 AM - 10:00 PM
- Saturday: 7:00 AM - 8:00 PM
- Sunday: 8:00 AM - 6:00 PM

Membership Plans:
- Basic: $29/month - access to gym floor and locker rooms
- Pro: $59/month - includes group classes and sauna
- Elite: $99/month - unlimited classes, personal trainer session (1x/month), recovery room

Cancellation Policy:
Members may cancel anytime with 30 days written notice. No cancellation fees apply. Refunds are not issued for partial months.

Class Schedule:
- HIIT: Mon/Wed/Fri at 6:00 AM and 5:30 PM
- Yoga: Tue/Thu at 7:00 AM and 6:00 PM
- Spin: Mon/Wed at 12:00 PM and Sat at 9:00 AM
- Strength: Tue/Thu/Sat at 8:00 AM

Trainers:
- Alex Rivera - Certified Personal Trainer, specializes in strength and conditioning
- Maria Chen - Yoga & Mobility Coach, 10+ years experience
- DJ Carter - HIIT & Spin Instructor, former collegiate athlete

FAQs:
- Do you offer a free trial? Yes, we offer a free 3-day pass for first-time visitors.
- Is there parking? Yes, free parking is available behind the building.
- Do you have showers? Yes, all plans include access to showers and locker rooms.
- Can I freeze my membership? Yes, members can freeze for up to 60 days per year at no cost."""
