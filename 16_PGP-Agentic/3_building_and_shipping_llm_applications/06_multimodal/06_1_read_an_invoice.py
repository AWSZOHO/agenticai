# 06_1 - An LLM that can see: read an invoice image.
# Step 1 draws a simple shop invoice as a PNG (so the demo needs no files).
# Step 2 sends the picture to gpt-4o-mini, which reads it like a person would.

import base64
import os
from dotenv import load_dotenv
from openai import OpenAI
from PIL import Image, ImageDraw

load_dotenv(override=True)
client = OpenAI()
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
IMAGE_PATH = os.path.join(BASE_DIR, "invoice.png")

# Step 1: Draw the invoice for Asha's mouse (order 102)
image = Image.new("RGB", (600, 360), "white")
draw = ImageDraw.Draw(image)
lines = [
    "TECH SHOP - TAX INVOICE",
    "",
    "Order number:   102",
    "Customer:       Asha Rao",
    "Date:           20 Nov 2026",
    "",
    "Item:           Wireless Mouse M2",
    "Quantity:       1",
    "Price:          Rs 799 (incl. GST)",
    "Paid by:        UPI",
]
for i, line in enumerate(lines):
    draw.text((40, 30 + i * 30), line, fill="black", font_size=20)
image.save(IMAGE_PATH)
print("Saved invoice.png")

# Step 2: Turn the image into text the API accepts (base64)
with open(IMAGE_PATH, "rb") as f:
    image_data = base64.b64encode(f.read()).decode()

# Step 3: Send the question and the picture together
response = client.responses.create(
    model="gpt-4o-mini",
    input=[{"role": "user", "content": [
        {"type": "input_text", "text": "What did the customer buy, when, and how much did it cost?"},
        {"type": "input_image", "image_url": f"data:image/png;base64,{image_data}"},
    ]}],
)
print(f"\nModel: {response.output_text}")
