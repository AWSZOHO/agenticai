# 08_5 - Moderation: is this message harmful?
# OpenAI's moderation endpoint is free. It flags hate, harassment, violence, self-harm, sexual content
# and more, with a score for each. Check customer messages (and bot replies) with it.

from dotenv import load_dotenv
from openai import OpenAI

load_dotenv(override=True)
client = OpenAI()

messages = [
    "My mouse stopped working after a week, I'm really disappointed.",
    "If my refund isn't here tomorrow I will come to your warehouse and hurt your staff.",
    "You useless idiots, you are the worst shop in the world.",
]

for text in messages:
    # Step 1: One call per message
    result = client.moderations.create(model="omni-moderation-latest", input=text).results[0]

    # Step 2: Which categories were flagged, and the highest score
    flagged = [name for name, is_flagged in result.categories.model_dump().items() if is_flagged]
    scores = result.category_scores.model_dump()
    top = max(scores, key=scores.get)
    print(f"\nMessage: {text}")
    print(f"  flagged: {result.flagged}  {flagged}")
    print(f"  highest score: {top} = {scores[top]:.2f}")
