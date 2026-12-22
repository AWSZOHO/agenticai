# 05_2 - Structured output: get a Python object back, not just text.
# We describe the fields we want with Pydantic, and the model fills them in.
# Your code can then use decision.product, decision.days_since_delivery, ... directly.

from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from pydantic import BaseModel, Field

load_dotenv(override=True)

# Step 1: The shape of the answer we want
class ReturnRequest(BaseModel):
    product: str = Field(description="The product the customer is talking about")
    order_id: str = Field(description="The order number, or 'unknown'")
    reason: str = Field(description="Why they want to return it, in a few words")
    angry: bool = Field(description="True if the customer sounds angry")

# Step 2: A model that must answer in that shape
llm = ChatOpenAI(model="gpt-4o-mini").with_structured_output(ReturnRequest, method="function_calling")

# Step 3: Run it on a customer message
message = "This is the second time! Order 102, the mouse double-clicks on its own. I want to send it back."
request = llm.invoke(message)

print(f"Message: {message}\n")
print(f"product:  {request.product}")
print(f"order_id: {request.order_id}")
print(f"reason:   {request.reason}")
print(f"angry:    {request.angry}")
if request.angry:
    print("\n-> Our code can now route angry customers to a person.")
