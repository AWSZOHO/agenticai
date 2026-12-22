# 06_5 - Text to speech: the bot reads its answer aloud.
# gpt-4o-mini-tts turns text into an MP3 file. The instructions set the tone of voice.

import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv(override=True)
client = OpenAI()
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

reply = ("Hi Asha. Your mouse can be returned within 7 days of delivery. "
         "Open My Orders, choose order 102 and click Return. Our courier will pick it up within 2 working days.")

# Step 1: Ask for speech, with a voice and a speaking style
with client.audio.speech.with_streaming_response.create(
    model="gpt-4o-mini-tts",
    voice="coral",
    input=reply,
    instructions="Speak like a warm, calm customer support agent.",
) as response:
    # Step 2: Save the audio
    response.stream_to_file(os.path.join(BASE_DIR, "reply.mp3"))

print("Saved reply.mp3 - play it to hear the answer")
