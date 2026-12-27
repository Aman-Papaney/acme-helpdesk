import os
from dotenv import load_dotenv

load_dotenv()

WEAVIATE_URL = os.getenv("weaviate_endpoint")
WEAVIATE_API_KEY = os.getenv("weaviate_admin_api_key")

