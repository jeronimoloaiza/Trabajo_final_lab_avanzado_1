from pymongo import MongoClient
from dotenv import load_dotenv
import os

# Cargar variables de entorno
load_dotenv()

# Obtener la URI de conexión
uri = os.getenv("MONGO_URI")

# Crear cliente MongoDB
client = MongoClient(uri)

# Base de datos
db = client.InstrumentationAndData

def get_collection():
    """Retorna la colección outdoorHeatTransfer"""
    return db["outdoorHeatTransfer"]
