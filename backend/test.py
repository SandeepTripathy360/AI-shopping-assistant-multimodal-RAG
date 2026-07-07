from google import genai
from dotenv import load_dotenv
import os

load_dotenv()

client = genai.Client(
    api_key=os.getenv("GOOGLE_API_KEY")
)

response = client.models.embed_content(
    model="gemini-embedding-001",
    contents="This is a test."
)

print(response.embeddings)