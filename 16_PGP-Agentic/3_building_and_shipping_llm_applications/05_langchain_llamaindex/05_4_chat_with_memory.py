# 05_4 - A chatbot that remembers the conversation.
# The model itself forgets everything between calls. So we keep a list of the messages so far
# and send the whole list every time - that is all "memory" means here.

from dotenv import load_dotenv
from langchain_core.messages import AIMessage, HumanMessage
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_openai import ChatOpenAI

load_dotenv(override=True)

# Step 1: A prompt with a place for the history
prompt = ChatPromptTemplate.from_messages([
    ("system", "You are a shop's support assistant. Mice: 7-day returns, 6-month warranty. "
               "Keyboards: 10-day returns, 1-year warranty. Reply in one sentence."),
    MessagesPlaceholder("history"),
    ("user", "{message}"),
])
chain = prompt | ChatOpenAI(model="gpt-4o-mini")

# Step 2: The memory - a plain list of messages
history = []

# Step 3: A conversation with Asha - the follow-ups only make sense with the history
for message in ["Hi, I'm Asha. I bought a mouse last week.", "How long is its warranty?", "And if it were a keyboard?"]:
    reply = chain.invoke({"history": history, "message": message})
    history.append(HumanMessage(message))
    history.append(AIMessage(reply.content))
    print(f"Asha: {message}\nBot:  {reply.content}\n")

# Step 4: Without the history, the model knows nothing about Asha
reply = chain.invoke({"history": [], "message": "What is my name, and what did I buy?"})
print(f"Empty history: What is my name, and what did I buy?\nBot:  {reply.content}")
print(f"\nMessages stored for Asha: {len(history)}")
