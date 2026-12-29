# crawlora-starbucks — Starbucks API client for Python

Python client for Crawlora's hosted Starbucks API. It exposes 5 API endpoints covering store locations, national menus, product details, and nutrition. Requests go to [Crawlora](https://crawlora.net/?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=starbucks-python-homepage); the package does not run a browser or scrape
Starbucks locally. A Crawlora account and `CRAWLORA_API_KEY` are required,
and API use is billed under your Crawlora account. Crawlora is independent from and not endorsed by
Starbucks or its owners.

[Try in Playground](https://crawlora.net/playground?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=starbucks-python-playground) · [Sign up](https://crawlora.net/signup?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=starbucks-python-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=starbucks-python-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=starbucks-python-pricing)

## Install

```sh
python -m pip install crawlora-starbucks
```

## Get an API key

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=starbucks-python-signup), then open the [Crawlora console](https://crawlora.net/app?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=starbucks-python-console) for API-key setup. Set your key in the shell before running the client:

```sh
export CRAWLORA_API_KEY="your-crawlora-api-key"
```

## Use

Save this example as `example.py`, then run `python example.py` after installing the package and setting your API key.

```python
import os

from crawlora_starbucks import StarbucksClient

api_key = os.environ.get("CRAWLORA_API_KEY")
if not api_key:
    raise RuntimeError("Set CRAWLORA_API_KEY before running this example.")

with StarbucksClient(api_key=api_key) as client:
    result_1 = client.menu()
    print(result_1)
    result_2 = client.stores(place='Seattle, WA')
    print(result_2)
```

The package also exports `Client` as an alias for `StarbucksClient`. Operation
methods are available directly in snake_case and through the `starbucks`
group. The async package client is `AsyncStarbucksClient`; see the [online
endpoint and parameter reference](https://github.com/Crawlora-org/crawlora-starbucks/blob/main/docs/usage.md) and [runnable example](https://github.com/Crawlora-org/crawlora-starbucks/blob/main/examples/python.py).

### Async usage

The package also exports `AsyncClient` for asynchronous requests:

```python
import asyncio
import os

from crawlora_starbucks import AsyncClient

async def main():
    api_key = os.environ.get("CRAWLORA_API_KEY")
    if not api_key:
        raise RuntimeError("Set CRAWLORA_API_KEY before running this example.")
    async with AsyncClient(api_key=api_key) as client:
        result_1 = await client.menu()
        print(result_1)

asyncio.run(main())
```

See the [runnable example](https://github.com/Crawlora-org/crawlora-starbucks/blob/main/examples/python.py) for a complete usage example.

## Supported Starbucks API endpoints

This package exposes every route below through direct snake_case methods and the `starbucks` group. See the [endpoint and parameter reference](https://github.com/Crawlora-org/crawlora-starbucks/blob/main/docs/usage.md) for complete input details.

| Method | Endpoint | API operation | Description |
| --- | --- | --- | --- |
| `GET` | `/starbucks/menu` | `starbucks-menu` | Browse the full Starbucks menu |
| `GET` | `/starbucks/nearest-store` | `starbucks-nearest-store` | Locate the closest Starbucks to a coordinate |
| `GET` | `/starbucks/product/{product_number}/{form}` | `starbucks-product` | Get one Starbucks product with nutrition |
| `POST` | `/starbucks/product/{product_number}/{form}/nutrition` | `starbucks-nutrition` | Recalculate nutrition for a customized Starbucks drink |
| `GET` | `/starbucks/stores` | `starbucks-stores` | Find nearby Starbucks stores worldwide |

## Configuration

Pass your key through `api_key` or read `CRAWLORA_API_KEY` from the environment.
Keep credentials out of source control and logs. Requests go to Crawlora's
hosted API.
