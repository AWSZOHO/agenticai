# 10_4 - PEFT with LoRA: teach a small local model to route support messages.
# The task: read a customer message and pick its category (shipping, payments, returns, ...).
# LoRA freezes the whole model (DistilBERT, 67 million numbers) and trains a few small extra
# parts - about 1% of the size. Runs on a laptop CPU in a few minutes. No API key needed.

import os
import pandas as pd
import torch
from datasets import Dataset
from peft import LoraConfig, TaskType, get_peft_model
from transformers import (AutoModelForSequenceClassification, AutoTokenizer, DataCollatorWithPadding,
                          Trainer, TrainingArguments)

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
CATEGORIES = ["shipping", "payments", "returns", "orders", "account", "warranty", "offers"]

# Step 1: 280 labelled customer messages, 80% to train and 20% to test
df = pd.read_csv(os.path.join(BASE_DIR, "..", "data", "support_messages.csv"))
df["label"] = df["category"].map(CATEGORIES.index)
data = Dataset.from_pandas(df[["text", "label"]]).train_test_split(test_size=0.2, seed=42)

# Step 2: The small base model and its tokenizer
tokenizer = AutoTokenizer.from_pretrained("distilbert-base-uncased")
model = AutoModelForSequenceClassification.from_pretrained("distilbert-base-uncased", num_labels=len(CATEGORIES))
data = data.map(lambda batch: tokenizer(batch["text"], truncation=True), batched=True)

# Step 3: How many test messages does the model get right?
def accuracy():
    correct = 0
    for row in data["test"]:
        inputs = tokenizer(row["text"], return_tensors="pt")
        with torch.no_grad():
            correct += int(model(**inputs).logits.argmax()) == row["label"]
    return correct / len(data["test"])

print(f"Before training: {accuracy():.0%} right (7 categories, so guessing gives about 14%)")

# Step 4: Add LoRA - freeze the model, add small trainable parts to two layers of each block
lora_config = LoraConfig(task_type=TaskType.SEQ_CLS, r=8, lora_alpha=16, target_modules=["q_lin", "v_lin"])
model = get_peft_model(model, lora_config)
model.print_trainable_parameters()

# Step 5: Train
trainer = Trainer(
    model=model,
    args=TrainingArguments(output_dir=os.path.join(BASE_DIR, "_lora_scratch"), num_train_epochs=8,
                           learning_rate=2e-3, per_device_train_batch_size=16, save_strategy="no",
                           report_to="none", logging_steps=20),
    train_dataset=data["train"],
    data_collator=DataCollatorWithPadding(tokenizer),
)
trainer.train()
print(f"\nAfter training: {accuracy():.0%} right")

# Step 6: Save only the small LoRA parts
model.save_pretrained(os.path.join(BASE_DIR, "shop_router_adapter"))
print("Saved the adapter to shop_router_adapter/")
