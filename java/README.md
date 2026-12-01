# Crawlora Fever API client for Java

The official Java client for Crawlora's hosted Fever API. It exposes 8 endpoints covering public event and experience discovery, cities, and venues. Requests use your `x-api-key`; the client does not connect to the upstream site directly.

[Try in Playground](https://crawlora.net/playground?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=fever-java-playground) · [Sign up](https://crawlora.net/signup?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=fever-java-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=fever-java-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=fever-java-pricing)

## Install

```xml
<dependency>
  <groupId>net.crawlora</groupId>
  <artifactId>crawlora-fever</artifactId>
  <version>0.3.0</version>
</dependency>
```

## Use

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=fever-java-signup), then open the [Crawlora console](https://crawlora.net/app?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=fever-java-console) to get an API key.

```java
import net.crawlora.fever.Client;
import java.time.Duration;
import java.util.Map;

try (Client client = new Client(System.getenv("CRAWLORA_API_KEY"))) {
    Object result = client.cities(Map.ofEntries(Map.entry("query", "sample")));
    System.out.println(result);
}
```

Each operation has a direct method that accepts the parameters documented for that endpoint. Use `client.request(operationId, params)` for generic dispatch. `Client.OPERATION_IDS`, `Client.OPERATION_COUNT`, `client.getOperationIds()`, and `client.getOperationCount()` describe this platform's operations only.

For custom hosted API routing and timeouts, use `new Client(apiKey, baseUrl, Duration.ofSeconds(20))`. Text responses are returned as `String`; JSON responses are parsed into Java maps, lists, and scalar values.

## Supported Fever API endpoints

Browse every route included in this Java package. The [endpoint reference](https://github.com/Crawlora-org/crawlora-fever/blob/main/docs/usage.md) also lists parameters and response details.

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

## Links

- [Crawlora](https://crawlora.net/?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=fever-java-homepage)
- [Crawlora platform clients](https://github.com/Crawlora-org/crawlora-fever)
- [API documentation](https://crawlora.net/docs?utm_source=maven-central&utm_medium=referral&utm_campaign=platform-clients&utm_content=fever-java-api-docs)
