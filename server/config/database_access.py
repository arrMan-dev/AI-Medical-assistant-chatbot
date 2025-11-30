import os
from motor.motor_asyncio import AsyncIOMotorClient
import urllib.parse
from dotenv import load_dotenv
import certifi
import asyncio
ca = certifi.where()

load_dotenv()


username ="arrismanduma_db_user"
password = "cSExhM8d2ecLoqnJ"

import pymongo
from urllib.parse import quote_plus

username_encoded = quote_plus(username)
password_encoded= quote_plus(password)
cluster = '<cluster0.byfiorx.mongodb.net'
authSource = 'admin'
authMechanism = 'SCRAM-SHA-256'

uri = 'mongodb+srv://' + username_encoded + ':' + password_encoded + '@' + cluster + '/'

client = pymongo.MongoClient(uri, tls=True, tlsCAFile=ca)

db_name = client["rag-user"]
users_collection = db_name["user"]
print(users_collection.count_documents({}))

