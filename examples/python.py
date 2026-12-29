import os

from crawlora_starbucks import StarbucksClient

api_key = os.environ.get("CRAWLORA_API_KEY")
if not api_key:
    raise RuntimeError("Set CRAWLORA_API_KEY before running this example.")

with StarbucksClient(api_key=api_key) as client:
    menu = client.menu()
    print('menu', menu)
    stores = client.stores(place='Seattle, WA')
    print('stores', stores)
