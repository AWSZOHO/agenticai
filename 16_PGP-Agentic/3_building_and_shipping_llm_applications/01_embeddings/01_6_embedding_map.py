# 01_6 - A map of meaning.
# Each FAQ question is a point with 384 numbers. PCA squeezes them down to 2 numbers
# so we can draw them. Questions on the same topic land near each other.
# Saves faq_map.png next to this script.

import csv
import os
import matplotlib.pyplot as plt
from sentence_transformers import SentenceTransformer
from sklearn.decomposition import PCA

model = SentenceTransformer("all-MiniLM-L6-v2")
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# Step 1: Load and embed the 48 FAQ questions
with open(os.path.join(BASE_DIR, "..", "data", "faq.csv"), encoding="utf-8") as f:
    faq = list(csv.DictReader(f))
vectors = model.encode([row["question"] for row in faq])

# Step 2: From 384 numbers down to 2
points = PCA(n_components=2).fit_transform(vectors)
print(f"Before: {vectors.shape[1]} numbers per question.  After: {points.shape[1]}.")

# Step 3: Draw one dot per question, one colour per category
plt.figure(figsize=(10, 7))
for category in sorted(set(row["category"] for row in faq)):
    rows = [i for i, row in enumerate(faq) if row["category"] == category]
    plt.scatter(points[rows, 0], points[rows, 1], label=category, s=60)
for i in [0, 2, 1, 34, 40]:      # label a few questions
    plt.annotate(faq[i]["question"], points[i], fontsize=8, xytext=(5, 5), textcoords="offset points")
plt.legend()
plt.title("Shop FAQ questions - similar meanings sit together")
plt.savefig(os.path.join(BASE_DIR, "faq_map.png"), dpi=120, bbox_inches="tight")
print("Saved faq_map.png")
