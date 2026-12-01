from pymongo import MongoClient
import os
from dotenv import load_dotenv
load_dotenv()
db_connection = os.getenv("MONGODB_CONNECTION")
#Base de datos local
#db_client = MongoClient().local

#Base de datos remota
db_client = MongoClient(f"{db_connection}").test