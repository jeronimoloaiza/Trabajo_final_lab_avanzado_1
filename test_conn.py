from pymongo import MongoClient
import os

uri = os.getenv("MONGO_URI")
client = MongoClient(uri, serverSelectionTimeoutMS=5000)

try:
    print(client.server_info())  # Fuerza conexión
    print("✅ Conexión exitosa a MongoDB Atlas")
except Exception as e:
    print("❌ Error de conexión:", e)
