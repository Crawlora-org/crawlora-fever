# Fever API endpoint reference and client usage

This reference lists all 8 public Fever API endpoints exposed by the JavaScript/TypeScript, Python, Go, Ruby, Java, PHP, and Rust clients, including the `@crawlora-org/fever`, `crawlora-fever`, and `crawlora-fever` packages. The clients call Crawlora's hosted API. Set `CRAWLORA_API_KEY` to a key for your Crawlora account before making requests. Service usage is billed under that account. These clients do not run a browser or scrape Fever locally; Crawlora is independent from and not endorsed by Fever or its owners.

The package tracks the public API contract revision `sha256:7d37b5ba899bf723bf347fb842ae5c48575d2e5222bdb401998950ff2b28b67e` bundled with release `0.3.0`. Maintainers can preview daily contract updates with the repository's `Sync live API contract` workflow; unchanged contracts do not produce package releases.

All language packages expose the selected public API operations in the bundled contract. JavaScript uses camelCase methods, Python and Rust use snake_case methods. JavaScript, Python, and Rust methods are grouped under `fever`; Rust uses typed parameter structs and returns the complete HTTP response.

## Examples

The checked-in examples discover current entities or feeds before making the related requests, using parameter names and values supported by the API contract:

- [JavaScript](../examples/javascript.mjs)
- [Python](../examples/python.py)
- [Rust](../rust/examples/quick_start.rs)



## Complete operation reference

Required and optional parameter names below come from this package's generated OpenAPI contract. Path parameters are passed alongside query and body values in the same method argument object/keywords.

| JavaScript | Python | Rust | Endpoint | Parameters | Description |
| --- | --- | --- | --- | --- | --- |
| `cities` | `cities` | `fever.cities` | `GET /fever/cities` | `query` (query, required), `locale` (query, optional) | Search Fever cities by name |
| `feed` | `feed` | `fever.feed` | `GET /fever/feed` | `city_code` (query, required), `pill_id` (query, optional) | List one city's curated Fever feed rows and the feed's pill filter enum |
| `filters` | `filters` | `fever.filters` | `GET /fever/filters` | `city_code` (query, required) | List one city's complete Fever category and date filter value space |
| `plan` | `plan` | `fever.plan` | `GET /fever/plan` | `plan_id` (query, required) | Get one Fever plan's detail record |
| `planPlaces` | `plan_places` | `fever.plan_places` | `GET /fever/plan-places` | `plan_id` (query, required) | List the venue cards for one Fever plan |
| `plans` | `plans` | `fever.plans` | `GET /fever/plans` | `city_code` (query, required), `query` (query, optional), `locale` (query, optional), `latitude` (query, optional), `longitude` (query, optional), `page` (query, optional), `page_size` (query, optional), `whatplanfilter_id` (query, optional), `date_start` (query, optional), `date_end` (query, optional), `sort_type` (query, optional; values: `popularity`, `price`, `rating`, `closest_session`, `distance`, `random`, `id`), `ne_lat` (query, optional), `ne_lng` (query, optional), `sw_lat` (query, optional), `sw_lng` (query, optional) | List and filter Fever plans for a city |
| `planSimilar` | `plan_similar` | `fever.plan_similar` | `GET /fever/plan-similar` | `plan_id` (query, required), `city_code` (query, required) | List the plans Fever relates to one plan, in one city |
| `topCities` | `top_cities` | `fever.top_cities` | `GET /fever/top-cities` | — | List Fever's fixed top-city seed |

## Client forms

- JavaScript: import `FeverClient` (also exported as `Client`) from `@crawlora-org/fever`; use `new FeverClient({ apiKey })` and `await client.method({ ... })`.
- Python: import `FeverClient` (also exported as `Client`) from `crawlora_fever`; use `with FeverClient(api_key=...) as client` and `client.method(...)`.
- Python async class: `AsyncFeverClient`, used with `async with` and `await`.
- Rust: add `crawlora-fever` with Cargo; import `Client` and the generated operation parameter struct, then call `client.fever.<snake_case_method>(params).await`. See the [Rust example](https://github.com/Crawlora-org/crawlora-fever/blob/main/rust/examples/quick_start.rs).

See the package READMEs for installation details. Keep API keys in environment variables or a secret store; do not commit them.
