#from pymongo import MongoClient 
#db_client=MongoClient().local #apunta a la base de datos local
#powershell
import os
from pathlib import Path
from dotenv import load_dotenv
from pymongo import MongoClient
from pymongo.errors import ConnectionFailure

# Obtener raíz del proyecto (dos niveles arriba de client.py)
BASE_DIR = Path(__file__).resolve().parent.parent

# Cargar .env explícitamente
dotenv_path = BASE_DIR / ".env"
load_dotenv(dotenv_path)

print("Ruta .env:", dotenv_path)  # DEBUG
print("Existe .env:", dotenv_path.exists())  # DEBUG

MONGO_URL = os.getenv("MONGO_URL")
print("MONGO_URL detectada:", MONGO_URL)  # DEBUG

if not MONGO_URL:
    raise ValueError("MONGO_URL no definida")

try:
    client = MongoClient(MONGO_URL, serverSelectionTimeoutMS=5000)
    client.admin.command("ping")
    print("✅ Conectado a MongoDB Atlas")
except ConnectionFailure as e:
    raise ConnectionError(f"Error conectando a MongoDB: {e}")

db_client = client.get_default_database()
