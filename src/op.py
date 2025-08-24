from db_connection import get_collection
collection = get_collection()

docs = list(collection.find().limit(3))
print("Docs:", docs)
