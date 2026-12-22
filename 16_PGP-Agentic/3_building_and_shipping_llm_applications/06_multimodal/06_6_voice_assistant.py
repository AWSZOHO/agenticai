# 06_6 - A voice assistant: speech in, speech out.
#   1. The customer's spoken question (we make it with text-to-speech, so you need no microphone)
#   2. Speech to text  (gpt-4o-mini-transcribe)
#   3. Answer from the policy  (gpt-4o-mini)
#   4. Text to speech  (gpt-4o-mini-tts)

import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv(override=True)
client = OpenAI()
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
QUESTION_MP3 = os.path.join(BASE_DIR, "question.mp3")
ANSWER_MP3 = os.path.join(BASE_DIR, "answer.mp3")

with open(os.path.join(BASE_DIR, "..", "data", "shop_policies.txt"), encoding="utf-8") as f:
    policy = f.read()

# Step 1: Make a recording of the customer's question (stands in for a real phone call)
with client.audio.speech.with_streaming_response.create(
    model="gpt-4o-mini-tts", voice="ash",
    input="Hello, I paid cash on delivery for my keyboard. If I return it, how do I get my money back?",
) as response:
    response.stream_to_file(QUESTION_MP3)

# Step 2: Speech to text
with open(QUESTION_MP3, "rb") as audio:
    question = client.audio.transcriptions.create(model="gpt-4o-mini-transcribe", file=audio).text
print(f"Heard:  {question}")

# Step 3: Answer from the policy - short, because it will be spoken
answer = client.responses.create(
    model="gpt-4o-mini",
    instructions="You are a shop's phone assistant. Answer in 2 short sentences, using ONLY the policy.\n\n" + policy,
    input=question,
).output_text
print(f"Answer: {answer}")

# Step 4: Text to speech
with client.audio.speech.with_streaming_response.create(model="gpt-4o-mini-tts", voice="coral", input=answer) as response:
    response.stream_to_file(ANSWER_MP3)
print("\nSaved question.mp3 and answer.mp3")
