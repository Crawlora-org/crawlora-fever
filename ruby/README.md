# Crawlora Fever API client for Ruby (`crawlora-fever`)

This Ruby gem calls Crawlora's hosted Fever API at `https://api.crawlora.net/api/v1`. It exposes 8 endpoints covering public event and experience discovery, cities, and venues; it does not call or scrape Fever directly. Requests require your Crawlora API key and use your account's service plan.

[Try in Playground](https://crawlora.net/playground?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=fever-ruby-playground) · [Sign up](https://crawlora.net/signup?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=fever-ruby-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=fever-ruby-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=fever-ruby-pricing)

## Install

```ruby
gem "crawlora-fever"
```

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=fever-ruby-signup), open the [Crawlora console](https://crawlora.net/app?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=fever-ruby-console) to get an API key, and set `CRAWLORA_API_KEY` before running the client:

```ruby
require "json"
require "crawlora/fever"

client = Crawlora::Fever::Client.new
result = client.request("fever-cities", JSON.parse("{\"query\": \"sample\"}"))
puts result
client.close
```

Use an operation-specific method for normal calls. `request(operation_id, params = {}, response_type: :auto)` is available for every operation. `response_type: :text` returns raw response text. This gem includes 8 API operations.

```ruby
client = Crawlora::Fever::Client.new(api_key: ENV.fetch("CRAWLORA_API_KEY"), timeout: 30)
# client.<operation_method>(<endpoint parameters>)
client.close
```

Client options include `api_key`, `base_url`, and `timeout`. Ruby stdlib provides the HTTP and JSON support.

## Supported Fever API endpoints

Browse every route included in this gem. The [endpoint reference](https://github.com/Crawlora-org/crawlora-fever/blob/main/docs/usage.md) includes parameter and response details.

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

See [Crawlora](https://crawlora.net/?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=fever-ruby-homepage), the [API documentation](https://crawlora.net/docs?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=fever-ruby-api-docs), and [the package repository](https://github.com/Crawlora-org/crawlora-fever) for account setup, the API operation reference, and release history.
