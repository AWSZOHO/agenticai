# 02_3 - Add, read, update and delete records (CRUD) in Chroma.
# A vector database is still a database: records change when the shop's rules change.
# This demo uses an in-memory database, so nothing is saved.

import chromadb

client = chromadb.EphemeralClient()
collection = client.create_collection("faq_crud")

# Step 1: Create - add two records
collection.add(
    ids=["9", "41"],
    documents=["What are the delivery charges?", "Do products come with a warranty?"],
    metadatas=[{"answer": "Free above Rs 999, otherwise Rs 49.", "category": "shipping"},
               {"answer": "Mice have a 6-month warranty.", "category": "warranty"}],
)
print("After add:   ", collection.count(), "records")

# Step 2: Read - get a record by its id
record = collection.get(ids=["9"])
print("Read id 9:   ", record["metadatas"][0]["answer"])

# Step 3: Update - the shop raises the free-delivery limit
collection.update(ids=["9"], metadatas=[{"answer": "Free above Rs 1499, otherwise Rs 49.", "category": "shipping"}])
print("Updated id 9:", collection.get(ids=["9"])["metadatas"][0]["answer"])

# Step 4: Upsert - update if the id exists, add if it does not
collection.upsert(
    ids=["7"],
    documents=["Is express delivery available?"],
    metadatas=[{"answer": "Pune and Mumbai orders usually arrive in 2 days.", "category": "shipping"}],
)
print("After upsert:", collection.count(), "records")

# Step 5: Read with a filter - all shipping records
shipping = collection.get(where={"category": "shipping"})
print("Shipping:    ", shipping["documents"])

# Step 6: Delete
collection.delete(ids=["41"])
print("After delete:", collection.count(), "records")
