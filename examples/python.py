import os

from crawlora_fever import FeverClient

api_key = os.environ.get("CRAWLORA_API_KEY")
if not api_key:
    raise RuntimeError("Set CRAWLORA_API_KEY before running this example.")

with FeverClient(api_key=api_key) as client:
    top_cities = client.top_cities()
    print('top_cities', top_cities)
    cities = client.cities(query='New York')
    print('cities', cities)
