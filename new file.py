import os
from dotenv import load_dotenv

# Load .env file variables
load_dotenv()

user = os.getenv("POSTGRES_USER")
password = os.getenv("POSTGRES_PASSWORD")
db = os.getenv("POSTGRES_DB")
port = os.getenv("POSTGRES_PORT")

print(user,password,db,port)



