import os
from google import genai
from dotenv import load_dotenv

# 1. Load environment variables from the .env file
load_dotenv()

# 2. Fetch the API key and add a safety check
api_key = os.getenv("GEMINI_API_KEY")
if not api_key or api_key == "YOUR_GEMINI_API_KEY":
    raise ValueError("API Key not found! Please check your .env file.")

# 3. Initialize the new Client
client = genai.Client(api_key=api_key)

TONE_DESCRIPTIONS = {
    "formal":     "highly professional and formal, using polished corporate language",
    "friendly":   "warm, friendly, and personable while remaining professional",
    "casual":     "relaxed and conversational in tone",
    "apology":    "sincere, empathetic, and apologetic",
    "request":    "polite and persuasive, making a clear request",
    "persuasive": "compelling, persuasive, and motivating"
}

LENGTH_INSTRUCTIONS = {
    "short":  "Keep the email concise — 3 to 5 sentences in the body.",
    "medium": "Write a moderate-length email — 2 to 3 paragraphs in the body.",
    "long":   "Write a detailed, thorough email — 4 or more paragraphs in the body."
}

def generate_email(subject, recipient, purpose, tone, length, sender):
    tone_desc    = TONE_DESCRIPTIONS.get(tone, tone)
    length_instr = LENGTH_INSTRUCTIONS.get(length, "")
    auto_subject = subject == "Generate an appropriate subject for this email"

    prompt = f"""You are a professional AI email writing assistant.

Your task is to write a single complete email. The email must be {tone_desc}.

{"First, create a suitable subject line based on the purpose." if auto_subject else f"Subject: {subject}"}

Structure the email as follows:
1. Subject Line (clearly labeled as "Subject: ...")
2. Greeting (addressed to {"the recipient" if not recipient else recipient})
3. Email Body — {length_instr}
4. Closing line
5. Signature from {sender if sender else "[Your Name]"}

Details to incorporate:
- Recipient Name: {recipient if recipient else "the recipient"}
- Purpose: {purpose}
- Tone: {tone_desc}
- Sender Name: {sender if sender else "[Your Name]"}

Important:
- The email must feel natural and human-written.
- Do NOT add extra commentary, just provide the email itself.
- Ensure the subject line is on the first line of your response.
"""

    # 4. Use the new syntax for generating content
    response = client.models.generate_content(
        model='gemini-2.5-flash-lite',
        contents=prompt,
        config={
            "temperature": 0.7
        }
    )
    
    return response.text.strip()