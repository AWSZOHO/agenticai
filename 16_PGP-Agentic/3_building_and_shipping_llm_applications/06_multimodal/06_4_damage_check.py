# 06_4 - Picture + policy: is this covered by the warranty?
# A customer sends a photo with a warranty claim. The model looks at the photo and the
# warranty policy together and fills in a decision. Run 06_3 first to make damaged_mouse.png.

import base64
import os
from dotenv import load_dotenv
from openai import OpenAI
from pydantic import BaseModel

load_dotenv(override=True)
client = OpenAI()
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

POLICY = ("Mice have a 6-month warranty from delivery. Manufacturing defects are repaired or replaced free of charge "
          "during the warranty period. Physical damage, liquid damage and damage from a power surge are not covered.")

# Step 1: The decision we want back
class Claim(BaseModel):
    what_i_see: str
    physical_damage: bool
    covered_by_warranty: bool
    reply_to_customer: str

# Step 2: Load the photo
with open(os.path.join(BASE_DIR, "damaged_mouse.png"), "rb") as f:
    photo = base64.b64encode(f.read()).decode()

# Step 3: Photo + policy + customer message, in one request
message = "Hi, my mouse (order 102, delivered 20 Nov) stopped working. Photo attached. Please replace it under warranty."
response = client.responses.parse(
    model="gpt-4o-mini",
    instructions=f"You check warranty claims for a shop. Policy: {POLICY}",
    input=[{"role": "user", "content": [
        {"type": "input_text", "text": message},
        {"type": "input_image", "image_url": f"data:image/png;base64,{photo}"},
    ]}],
    text_format=Claim,
)
claim = response.output_parsed

print(f"Customer: {message}\n")
print(f"What the model sees:  {claim.what_i_see}")
print(f"Physical damage:      {claim.physical_damage}")
print(f"Covered by warranty:  {claim.covered_by_warranty}")
print(f"Reply:                {claim.reply_to_customer}")
