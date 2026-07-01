import os
from dotenv import load_dotenv

load_dotenv()  # Yeh line background se .env file ko load karegi
my_key = os.getenv("GROQ_API_KEY")

print("--- API KEY CHECK ---")
print("Kya key mili?:", my_key)