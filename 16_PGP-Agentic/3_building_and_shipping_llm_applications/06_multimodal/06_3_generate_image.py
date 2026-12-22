# 06_3 - Making an image from words.
# gpt-image-2 draws a picture from a description. We make the photo Asha sends with her warranty claim
# for the mouse from order 102 - a stand-in for a real customer photo,
# which 06_4 then checks. quality="low" keeps it fast and cheap (about a cent).

import base64
import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv(override=True)
client = OpenAI()
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# Step 1: Describe the picture
prompt = ("A phone photo of a black wireless computer mouse on a wooden desk. "
          "Its plastic top shell is cracked right across, and a small piece has broken off.")

# Step 2: Ask for one image
result = client.images.generate(model="gpt-image-2", prompt=prompt, size="1024x1024", quality="low")

# Step 3: The image comes back as base64 text - decode it and save a PNG
with open(os.path.join(BASE_DIR, "damaged_mouse.png"), "wb") as f:
    f.write(base64.b64decode(result.data[0].b64_json))
print("Saved damaged_mouse.png - open it to see the picture")
