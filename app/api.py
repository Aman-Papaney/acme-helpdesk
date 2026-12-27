import weaviate
from weaviate.classes.init import Auth
import os
from config import WEAVIATE_API_KEY, WEAVIATE_URL

client = weaviate.connect_to_weaviate_cloud(
    cluster_url=WEAVIATE_URL,
    auth_credentials=Auth.api_key(WEAVIATE_API_KEY),
)

print(client.is_ready())  # Should print: `True`

client.close()  # Free up resources