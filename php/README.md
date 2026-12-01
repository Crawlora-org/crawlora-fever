# Crawlora Fever API client for PHP (`crawlora/fever`)

This PHP package calls Crawlora's hosted Fever API at `https://api.crawlora.net/api/v1`. It exposes 8 endpoints covering public event and experience discovery, cities, and venues. It does not call or scrape Fever directly. Requests require a Crawlora API key and use your Crawlora account's service plan.

[Try in Playground](https://crawlora.net/playground?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=fever-php-playground) · [Sign up](https://crawlora.net/signup?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=fever-php-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=fever-php-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=fever-php-pricing)

## Install

```sh
composer require crawlora/fever
```

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=fever-php-signup), open the [Crawlora console](https://crawlora.net/app?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=fever-php-console) to get an API key, then set `CRAWLORA_API_KEY` in your environment.

```php
<?php
require __DIR__ . '/vendor/autoload.php';

$client = new Crawlora\Fever\Client(apiKey: getenv('CRAWLORA_API_KEY'));
$result = $client->request("fever-cities", ['query' => 'sample']);
print_r($result);
$client->close();
```

The client uses PHP cURL and JSON. Constructor options are `apiKey`, `baseUrl`, and `timeout`. Call the operation-specific method for direct access to each supported operation, or `request($operationId, $params, $responseType)` to dispatch by operation ID. Set `$responseType` to `text` for raw text output such as transcript formats. The package includes 8 API operations.

## Supported Fever API endpoints

Browse every route included in this Composer package. The [endpoint reference](https://github.com/Crawlora-org/crawlora-fever/blob/main/docs/usage.md) includes parameter and response details.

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

See [Crawlora](https://crawlora.net/?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=fever-php-homepage), the [API documentation](https://crawlora.net/docs?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=fever-php-api-docs), and the [PHP client source](https://github.com/Crawlora-org/crawlora-fever). The complete operation and parameter reference is in the [platform repository](https://github.com/Crawlora-org/crawlora-fever/blob/main/docs/usage.md).
