# crawlora-fever — Fever API client for Python

Python client for Crawlora's hosted Fever API. It exposes 8 API endpoints covering public event and experience discovery, cities, and venues. Requests go to [Crawlora](https://crawlora.net/?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=fever-python-homepage); the package does not run a browser or scrape
Fever locally. A Crawlora account and `CRAWLORA_API_KEY` are required,
and API use is billed under your Crawlora account. Crawlora is independent from and not endorsed by
Fever or its owners.

[Try in Playground](https://crawlora.net/playground?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=fever-python-playground) · [Sign up](https://crawlora.net/signup?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=fever-python-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=fever-python-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=fever-python-pricing)

## Install

```sh
python -m pip install crawlora-fever
```

## Get an API key

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=fever-python-signup), then open the [Crawlora console](https://crawlora.net/app?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=fever-python-console) for API-key setup. Set your key in the shell before running the client:

```sh
export CRAWLORA_API_KEY="your-crawlora-api-key"
```

## Use

Save this example as `example.py`, then run `python example.py` after installing the package and setting your API key.

```python
import os

from crawlora_fever import FeverClient

api_key = os.environ.get("CRAWLORA_API_KEY")
if not api_key:
    raise RuntimeError("Set CRAWLORA_API_KEY before running this example.")

with FeverClient(api_key=api_key) as client:
    result_1 = client.top_cities()
    print(result_1)
    result_2 = client.cities(query='New York')
    print(result_2)
```

The package also exports `Client` as an alias for `FeverClient`. Operation
methods are available directly in snake_case and through the `fever`
group. The async package client is `AsyncFeverClient`; see the [online
endpoint and parameter reference](https://github.com/Crawlora-org/crawlora-fever/blob/main/docs/usage.md) and [runnable example](https://github.com/Crawlora-org/crawlora-fever/blob/main/examples/python.py).

### Async usage

The package also exports `AsyncClient` for asynchronous requests:

```python
import asyncio
import os

from crawlora_fever import AsyncClient

async def main():
    api_key = os.environ.get("CRAWLORA_API_KEY")
    if not api_key:
        raise RuntimeError("Set CRAWLORA_API_KEY before running this example.")
    async with AsyncClient(api_key=api_key) as client:
        result_1 = await client.top_cities()
        print(result_1)

asyncio.run(main())
```

See the [runnable example](https://github.com/Crawlora-org/crawlora-fever/blob/main/examples/python.py) for a complete usage example.

## Supported Fever API endpoints

This package exposes every route below through direct snake_case methods and the `fever` group. See the [endpoint and parameter reference](https://github.com/Crawlora-org/crawlora-fever/blob/main/docs/usage.md) for complete input details.

| Method | Endpoint | API operation | Description |
| --- | --- | --- | --- |
| `GET` | `/fever/cities` | `fever-cities` | Search Fever cities by name |
| `GET` | `/fever/feed` | `fever-feed` | List one city's curated Fever feed rows and the feed's pill filter enum |
| `GET` | `/fever/filters` | `fever-filters` | List one city's complete Fever category and date filter value space |
| `GET` | `/fever/plan` | `fever-plan` | Get one Fever plan's detail record |
| `GET` | `/fever/plan-places` | `fever-plan-places` | List the venue cards for one Fever plan |
| `GET` | `/fever/plan-similar` | `fever-plan-similar` | List the plans Fever relates to one plan, in one city |
| `GET` | `/fever/plans` | `fever-plans` | List and filter Fever plans for a city |
| `GET` | `/fever/top-cities` | `fever-top-cities` | List Fever's fixed top-city seed |

## Configuration

Pass your key through `api_key` or read `CRAWLORA_API_KEY` from the environment.
Keep credentials out of source control and logs. Requests go to Crawlora's
hosted API.
