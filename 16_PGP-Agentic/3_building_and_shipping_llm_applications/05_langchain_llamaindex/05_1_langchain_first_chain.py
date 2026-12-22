# 05_1 - LangChain: your first chain.
# A chain joins small parts with the | sign: a prompt template -> the model -> an output parser.
# Each part takes the previous part's output, like a pipe.

from dotenv import load_dotenv
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate
from langchain_openai import ChatOpenAI

load_dotenv(override=True)

# Step 1: A prompt with a blank to fill in: {message}
prompt = ChatPromptTemplate.from_messages([
    ("system", "You are a friendly support assistant for an electronics shop. Reply in one sentence."),
    ("user", "{message}"),
])

# Step 2: The model and a parser that keeps just the text of the reply
llm = ChatOpenAI(model="gpt-4o-mini")
parser = StrOutputParser()

# Step 3: Join them into a chain
chain = prompt | llm | parser

# Step 4: Run it
reply = chain.invoke({"message": "Hi, my new mouse is not clicking properly."})
print(reply)

# Step 5: Run it on several messages at once
replies = chain.batch([{"message": "Do you deliver on Sundays?"}, {"message": "Thanks, the laptop is great!"}])
for r in replies:
    print("-", r)
