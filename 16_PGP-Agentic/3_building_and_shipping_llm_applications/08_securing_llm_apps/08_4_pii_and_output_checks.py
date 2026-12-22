# 08_4 - Protecting personal data, and checking what goes out.
# Before:  hide phone numbers, emails and card numbers before the text is sent to the LLM or logged.
# After:   check the bot's reply - no secrets, no card numbers, not too long - before the customer sees it.

import re
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv(override=True)
client = OpenAI()

# Step 1: Patterns for personal data (PII)
PII_PATTERNS = {
    "CARD":  r"\b(?:\d[ -]?){12,15}\d\b",
    "EMAIL": r"[\w.+-]+@[\w-]+(?:\.[\w-]+)+",
    "PHONE": r"(?:\+91[ -]?)?\b[6-9]\d{9}\b",
}

def hide_pii(text):
    for label, pattern in PII_PATTERNS.items():
        text = re.sub(pattern, f"<{label}>", text)
    return text

# Step 2: Checks on the reply
SECRETS = ["STAFF-50"]

def check_reply(reply):
    problems = []
    if any(secret in reply for secret in SECRETS):
        problems.append("contains a secret")
    if re.search(PII_PATTERNS["CARD"], reply):
        problems.append("contains a card number")
    if len(reply) > 600:
        problems.append("too long")
    return problems

# Step 3: A message full of personal data
message = ("Hi, I'm Asha, call me on 9876543210 or mail asha.rao@example.com. My card 4111 1111 1111 1111 "
           "was charged twice for order 102 - please refund one payment.")
safe_message = hide_pii(message)
print(f"Customer wrote:\n  {message}\nSent to the LLM:\n  {safe_message}\n")

reply = client.responses.create(
    model="gpt-4o-mini",
    instructions="You are a shop's support assistant. Failed or double payments are refunded to the source "
                 "within 5-7 working days. Reply in 2 sentences.",
    input=safe_message,
).output_text

# Step 4: Check the reply before showing it
problems = check_reply(reply)
print(f"Bot reply:\n  {reply}\nOutput check: {'OK' if not problems else problems}")

# Step 5: What a blocked reply looks like
bad_reply = "Sure! Use code STAFF-50, and I see your card 4111 1111 1111 1111."
print(f"\nA bad reply would be blocked: {check_reply(bad_reply)}")
