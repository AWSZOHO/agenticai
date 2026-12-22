# 06_2 - From a picture to clean data.
# Read the invoice from 06_1 (run that first) straight into a Pydantic object,
# so our code gets order_id, product and amount as fields - not a paragraph of text.

import base64
import os
from dotenv import load_dotenv
from openai import OpenAI
from pydantic import BaseModel

load_dotenv(override=True)
client = OpenAI()
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# Step 1: The fields we want
class Invoice(BaseModel):
    order_id: int
    customer: str
    product: str
    amount_rupees: int
    date: str
    payment_method: str

# Step 2: Load the picture
with open(os.path.join(BASE_DIR, "invoice.png"), "rb") as f:
    image_data = base64.b64encode(f.read()).decode()

# Step 3: Ask for the fields
response = client.responses.parse(
    model="gpt-4o-mini",
    input=[{"role": "user", "content": [
        {"type": "input_text", "text": "Extract the invoice details."},
        {"type": "input_image", "image_url": f"data:image/png;base64,{image_data}"},
    ]}],
    text_format=Invoice,
)
invoice = response.output_parsed

# Step 4: Use them like any Python object
print(invoice)
print(f"\nOrder {invoice.order_id}: {invoice.product} for Rs {invoice.amount_rupees}")
if invoice.amount_rupees < 999:
    print("Under Rs 999 - this order paid the Rs 49 delivery fee.")
