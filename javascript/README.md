# @crawlora-org/fever — Fever API client for JavaScript and TypeScript

JavaScript and TypeScript client for Crawlora's hosted Fever API.
It exposes 8 API endpoints for public event and experience discovery, cities, and venues through [Crawlora](https://crawlora.net/?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=fever-javascript-homepage). It does not run a browser or scrape Fever locally. A Crawlora account and `CRAWLORA_API_KEY` are required, and API use is billed under your Crawlora account. Crawlora is independent from and not endorsed by Fever or its owners.

[Try in Playground](https://crawlora.net/playground?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=fever-javascript-playground) · [Sign up](https://crawlora.net/signup?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=fever-javascript-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=fever-javascript-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=fever-javascript-pricing)

## Install

```sh
npm install @crawlora-org/fever
```

## Get an API key

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=fever-javascript-signup), then open the [Crawlora console](https://crawlora.net/app?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=fever-javascript-console) for API-key setup. Set your key in the shell before running the client:

```sh
export CRAWLORA_API_KEY="your-crawlora-api-key"
```

## Use

Save this example as `example.mjs`, then run `node example.mjs` after installing the package and setting your API key.

```js
import process from "node:process";
import { FeverClient } from "@crawlora-org/fever";

const apiKey = process.env.CRAWLORA_API_KEY;
if (!apiKey) throw new Error("Set CRAWLORA_API_KEY before running this example.");
const client = new FeverClient({ apiKey });
const result1 = await client.topCities({});
console.log(result1);
const result2 = await client.cities({ query: "New York" });
console.log(result2);
```

The client also exports `Client` as an alias for `FeverClient`. Operation
methods are available directly in camelCase and through the `fever`
group. See the full method and parameter list in the [online reference](https://github.com/Crawlora-org/crawlora-fever/blob/main/docs/usage.md).

Methods return promises and can be awaited. See the [runnable example](https://github.com/Crawlora-org/crawlora-fever/blob/main/examples/javascript.mjs) for a complete usage example.

## Supported Fever API endpoints

This package exposes each route below as a direct method and through the `fever` group. See the [endpoint and parameter reference](https://github.com/Crawlora-org/crawlora-fever/blob/main/docs/usage.md) for complete input details.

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

Pass your key through `apiKey` or set `CRAWLORA_API_KEY` and read it from the
environment. Keep credentials out of source control and logs. Requests are
made to Crawlora's hosted API. Response data and availability depend on
Crawlora's current API behavior.
