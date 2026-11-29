<?php

declare(strict_types=1);

namespace Crawlora\Fever;

class CrawloraException extends \RuntimeException
{
    public function __construct(string $message, public readonly ?int $status = null, public readonly ?string $operationId = null, public readonly ?string $responseBody = null, ?\Throwable $previous = null)
    {
        parent::__construct($message, 0, $previous);
    }
}

class ClientException extends CrawloraException {}
class ServerException extends CrawloraException {}
class NetworkException extends CrawloraException {}

final class Client
{
    private static array $operations;
    private bool $closed = false;
    private string $apiKey;
    private string $baseUrl;
    private float $timeout;
    private ?\Closure $transport;

    public const PLATFORM = 'fever';
    public const VERSION = '0.1.0';
    public const OPERATION_COUNT = 8;
    public const OPERATION_IDS = ["fever-cities", "fever-feed", "fever-filters", "fever-plan", "fever-plan-places", "fever-plan-similar", "fever-plans", "fever-top-cities"];

    public function __construct(?string $apiKey = null, string $baseUrl = 'https://api.crawlora.net/api/v1', float $timeout = 30.0, ?callable $transport = null)
    {
        $this->apiKey = $apiKey ?? (getenv('CRAWLORA_API_KEY') ?: '');
        $this->baseUrl = rtrim($baseUrl, '/');
        $this->timeout = $timeout;
        $this->transport = $transport === null ? null : \Closure::fromCallable($transport);
        self::$operations ??= json_decode(<<<'JSON'
{"fever-cities": {"bodyParam": null, "bodyRequired": false, "id": "fever-cities", "method": "GET", "params": [{"description": "City search text, e.g. new york", "in": "query", "name": "query", "required": true, "type": "string", "x-example": "new york"}, {"description": "Locale for results, defaults to en-US", "in": "query", "name": "locale", "type": "string", "x-example": "en-US"}], "path": "/fever/cities", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "query", "required": true, "type": "string"}, {"in": "query", "name": "locale", "type": "string"}], "security": ["ApiKeyAuth"]}, "fever-feed": {"bodyParam": null, "bodyRequired": false, "id": "fever-feed", "method": "GET", "params": [{"description": "Fever city code, e.g. NYC", "in": "query", "name": "city_code", "required": true, "type": "string", "x-example": "NYC"}, {"description": "Feed pill id to filter the rows, e.g. foodie; the accepted set is the pills array this endpoint returns", "in": "query", "name": "pill_id", "type": "string", "x-example": "foodie"}], "path": "/fever/feed", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "city_code", "required": true, "type": "string"}, {"in": "query", "name": "pill_id", "type": "string"}], "security": ["ApiKeyAuth"]}, "fever-filters": {"bodyParam": null, "bodyRequired": false, "id": "fever-filters", "method": "GET", "params": [{"description": "Fever city code, e.g. NYC", "in": "query", "name": "city_code", "required": true, "type": "string", "x-example": "NYC"}], "path": "/fever/filters", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "city_code", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "fever-plan": {"bodyParam": null, "bodyRequired": false, "id": "fever-plan", "method": "GET", "params": [{"description": "Numeric Fever plan id from fever-plans", "in": "query", "name": "plan_id", "required": true, "type": "integer", "x-example": 431445}], "path": "/fever/plan", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "plan_id", "required": true, "type": "integer"}], "security": ["ApiKeyAuth"]}, "fever-plan-places": {"bodyParam": null, "bodyRequired": false, "id": "fever-plan-places", "method": "GET", "params": [{"description": "Numeric Fever plan id from fever-plans", "in": "query", "name": "plan_id", "required": true, "type": "integer", "x-example": 431445}], "path": "/fever/plan-places", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "plan_id", "required": true, "type": "integer"}], "security": ["ApiKeyAuth"]}, "fever-plan-similar": {"bodyParam": null, "bodyRequired": false, "id": "fever-plan-similar", "method": "GET", "params": [{"description": "Numeric Fever plan id from fever-plans", "in": "query", "name": "plan_id", "required": true, "type": "integer", "x-example": 431445}, {"description": "Fever city code that scopes the related plans, e.g. NYC", "in": "query", "name": "city_code", "required": true, "type": "string", "x-example": "NYC"}], "path": "/fever/plan-similar", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "plan_id", "required": true, "type": "integer"}, {"in": "query", "name": "city_code", "required": true, "type": "string"}], "security": ["ApiKeyAuth"]}, "fever-plans": {"bodyParam": null, "bodyRequired": false, "id": "fever-plans", "method": "GET", "params": [{"description": "Fever city code, e.g. NYC", "in": "query", "name": "city_code", "required": true, "type": "string", "x-example": "NYC"}, {"description": "Free-text query; empty means no keyword filter", "in": "query", "name": "query", "type": "string", "x-example": "jazz"}, {"description": "Response language for the search index, defaults to en", "in": "query", "name": "locale", "type": "string", "x-example": "en"}, {"description": "Latitude of the search centre; supply with longitude. Defaults to the city's own centre", "in": "query", "name": "latitude", "type": "number", "x-example": 40.736009}, {"description": "Longitude of the search centre; supply with latitude", "in": "query", "name": "longitude", "type": "number", "x-example": -73.984188}, {"description": "1-based page number, defaults to 1", "in": "query", "name": "page", "type": "integer", "x-example": 1}, {"description": "Plans per page, defaults to 20, maximum 100", "in": "query", "name": "page_size", "type": "integer", "x-example": 20}, {"description": "Fever category id from fever-filters, e.g. 1040", "in": "query", "name": "whatplanfilter_id", "type": "string", "x-example": "1040"}, {"description": "Earliest session date in epoch SECONDS; required when date_end is set", "in": "query", "name": "date_start", "type": "integer", "x-example": 1794096000}, {"description": "Latest session date in epoch SECONDS; only with date_start", "in": "query", "name": "date_end", "type": "integer", "x-example": 1796688000}, {"description": "Result ordering", "enum": ["popularity", "price", "rating", "closest_session", "distance", "random", "id"], "in": "query", "name": "sort_type", "type": "string", "x-example": "popularity"}, {"description": "North-east corner latitude of a map bounding box; set all four box corners together", "in": "query", "name": "ne_lat", "type": "number", "x-example": 40.8}, {"description": "North-east corner longitude of the map bounding box", "in": "query", "name": "ne_lng", "type": "number", "x-example": -73.93}, {"description": "South-west corner latitude of the map bounding box", "in": "query", "name": "sw_lat", "type": "number", "x-example": 40.7}, {"description": "South-west corner longitude of the map bounding box", "in": "query", "name": "sw_lng", "type": "number", "x-example": -74.02}], "path": "/fever/plans", "pathParams": [], "produces": ["application/json"], "queryParams": [{"in": "query", "name": "city_code", "required": true, "type": "string"}, {"in": "query", "name": "query", "type": "string"}, {"in": "query", "name": "locale", "type": "string"}, {"in": "query", "name": "latitude", "type": "number"}, {"in": "query", "name": "longitude", "type": "number"}, {"in": "query", "name": "page", "type": "integer"}, {"in": "query", "name": "page_size", "type": "integer"}, {"in": "query", "name": "whatplanfilter_id", "type": "string"}, {"in": "query", "name": "date_start", "type": "integer"}, {"in": "query", "name": "date_end", "type": "integer"}, {"enum": ["popularity", "price", "rating", "closest_session", "distance", "random", "id"], "in": "query", "name": "sort_type", "type": "string"}, {"in": "query", "name": "ne_lat", "type": "number"}, {"in": "query", "name": "ne_lng", "type": "number"}, {"in": "query", "name": "sw_lat", "type": "number"}, {"in": "query", "name": "sw_lng", "type": "number"}], "security": ["ApiKeyAuth"]}, "fever-top-cities": {"bodyParam": null, "bodyRequired": false, "id": "fever-top-cities", "method": "GET", "params": [], "path": "/fever/top-cities", "pathParams": [], "produces": ["application/json"], "queryParams": [], "security": ["ApiKeyAuth"]}}
JSON, true, 512, JSON_THROW_ON_ERROR);
    }

    public function request(string $operationId, array $params = [], string $responseType = 'auto'): mixed
    {
        if ($this->closed) {
            throw new ClientException('Client is closed', null, $operationId);
        }
        $operation = self::$operations[$operationId] ?? null;
        if ($operation === null) {
            throw new ClientException('Unknown operation: ' . $operationId, null, $operationId);
        }
        if ($this->apiKey === '') {
            throw new ClientException('Crawlora API key is required', null, $operationId);
        }
        $payload = $this->requestBody($operation, $params);
        $url = $this->buildUrl($operation, $params);
        $headers = [
            'x-api-key: ' . $this->apiKey,
            'User-Agent: crawlora-fever-php/0.1.0',
            'Accept: ' . (in_array('text/plain', $operation['produces'], true) ? 'application/json, text/plain' : 'application/json'),
        ];
        if ($payload !== null) {
            $headers[] = 'Content-Type: application/json';
        }
        try {
            [$status, $contentType, $body] = $this->send($url, $headers, $operationId, $operation['method'], $payload);
        } catch (CrawloraException $exception) {
            throw $exception;
        } catch (\Throwable $exception) {
            throw new NetworkException('Crawlora request failed: ' . $exception->getMessage(), null, $operationId, null, $exception);
        }
        if ($status < 200 || $status >= 300) {
            $class = $status >= 500 ? ServerException::class : ClientException::class;
            throw new $class('Crawlora returned HTTP ' . $status, $status, $operationId, $body);
        }
        return $this->parseResponse($body, $contentType, $operation, $params, $responseType);
    }

    public function close(): void
    {
        $this->closed = true;
    }

    public function isClosed(): bool
    {
        return $this->closed;
    }

    public function operationCount(): int
    {
        return self::OPERATION_COUNT;
    }

    public function operationIds(): array
    {
        return self::OPERATION_IDS;
    }

    public function operations(): array
    {
        return self::$operations;
    }

    public function cities(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("fever-cities", $params, $responseType);
    }
    public function feed(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("fever-feed", $params, $responseType);
    }
    public function filters(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("fever-filters", $params, $responseType);
    }
    public function plan(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("fever-plan", $params, $responseType);
    }
    public function plan_places(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("fever-plan-places", $params, $responseType);
    }
    public function plan_similar(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("fever-plan-similar", $params, $responseType);
    }
    public function plans(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("fever-plans", $params, $responseType);
    }
    public function top_cities(mixed ...$params): mixed
    {
        $responseType = $params['_response_type'] ?? $params['response_type'] ?? 'auto';
        unset($params['_response_type'], $params['response_type']);
        return $this->request("fever-top-cities", $params, $responseType);
    }

    /** POST operations take their JSON body under the body parameter name or "body". */
    private function requestBody(array $operation, array $params): ?string
    {
        $name = $operation['bodyParam'] ?? null;
        if ($name === null) {
            return null;
        }
        $value = $params[$name] ?? ($params['body'] ?? null);
        if ($value === null) {
            if ($operation['bodyRequired'] ?? false) {
                throw new ClientException('Missing request body: ' . $name, null, $operation['id']);
            }
            return null;
        }
        return is_string($value) ? $value : json_encode($value, JSON_THROW_ON_ERROR);
    }

    private function buildUrl(array $operation, array $params): string
    {
        $known = array_column($operation['params'], 'name');
        if (($operation['bodyParam'] ?? null) !== null) {
            $known[] = 'body';
        }
        $unknown = array_diff(array_keys($params), $known, ['response_type', '_response_type']);
        if ($unknown !== []) {
            throw new ClientException('Unknown parameters: ' . implode(', ', $unknown), null, $operation['id']);
        }
        $path = $operation['path'];
        foreach ($operation['params'] as $param) {
            if ($param['in'] !== 'path') {
                continue;
            }
            $name = $param['name'];
            if (!array_key_exists($name, $params) || $params[$name] === null) {
                throw new ClientException('Missing path parameter: ' . $name, null, $operation['id']);
            }
            $path = str_replace('{' . $name . '}', rawurlencode((string) $params[$name]), $path);
        }
        $pairs = [];
        foreach ($operation['queryParams'] as $param) {
            $name = $param['name'];
            $value = $params[$name] ?? ($param['default'] ?? null);
            if ($value === null) {
                if ($param['required'] ?? false) {
                    throw new ClientException('Missing query parameter: ' . $name, null, $operation['id']);
                }
                continue;
            }
            $enumValues = $param['enum'] ?? ($param['items']['enum'] ?? null);
            $values = is_array($value) ? $value : [$value];
            $invalidEnum = false;
            foreach ($values as $item) {
                if ($enumValues !== null && !in_array((string) $item, array_map('strval', $enumValues), true)) {
                    $invalidEnum = true;
                    break;
                }
            }
            if ($invalidEnum) {
                throw new ClientException('Invalid value for ' . $name, null, $operation['id']);
            }
            if (is_array($value)) {
                $format = $param['collectionFormat'] ?? 'csv';
                if ($format === 'multi') {
                    foreach ($value as $item) {
                        $pairs[] = [rawurlencode($name), rawurlencode($this->stringify($item))];
                    }
                } else {
                    $separator = ['csv' => ',', 'ssv' => ' ', 'tsv' => "\t", 'pipes' => '|'][$format] ?? ',';
                    $pairs[] = [rawurlencode($name), rawurlencode(implode($separator, array_map([$this, 'stringify'], $value)))];
                }
            } else {
                $pairs[] = [rawurlencode($name), rawurlencode($this->stringify($value))];
            }
        }
        $query = implode('&', array_map(static fn(array $pair): string => $pair[0] . '=' . $pair[1], $pairs));
        return $this->baseUrl . $path . ($query === '' ? '' : '?' . $query);
    }

    private function stringify(mixed $value): string
    {
        if (is_bool($value)) {
            return $value ? 'true' : 'false';
        }
        if (is_array($value)) {
            return json_encode($value, JSON_THROW_ON_ERROR);
        }
        return (string) $value;
    }

    private function send(string $url, array $headers, string $operationId, string $method = 'GET', ?string $payload = null): array
    {
        if ($this->transport !== null) {
            $result = $method === 'POST'
                ? ($this->transport)($url, $headers, $this->timeout, $method, $payload)
                : ($this->transport)($url, $headers, $this->timeout);
            return [(int) $result['status'], (string) ($result['content_type'] ?? ''), (string) ($result['body'] ?? '')];
        }
        $handle = curl_init($url);
        if ($handle === false) {
            throw new NetworkException('Could not initialize cURL', null, $operationId);
        }
        curl_setopt_array($handle, $method === 'POST' ? [
            CURLOPT_POST => true,
            CURLOPT_POSTFIELDS => $payload ?? '',
            CURLOPT_RETURNTRANSFER => true,
            CURLOPT_HTTPHEADER => $headers,
            CURLOPT_TIMEOUT_MS => (int) ($this->timeout * 1000),
            CURLOPT_CONNECTTIMEOUT_MS => (int) ($this->timeout * 1000),
        ] : [
            CURLOPT_HTTPGET => true,
            CURLOPT_RETURNTRANSFER => true,
            CURLOPT_HTTPHEADER => $headers,
            CURLOPT_TIMEOUT_MS => (int) ($this->timeout * 1000),
            CURLOPT_CONNECTTIMEOUT_MS => (int) ($this->timeout * 1000),
        ]);
        $body = curl_exec($handle);
        if ($body === false) {
            $message = curl_error($handle);
            curl_close($handle);
            throw new NetworkException('Crawlora request failed: ' . $message, null, $operationId);
        }
        $status = (int) curl_getinfo($handle, CURLINFO_RESPONSE_CODE);
        $contentType = (string) curl_getinfo($handle, CURLINFO_CONTENT_TYPE);
        curl_close($handle);
        return [$status, $contentType, (string) $body];
    }

    private function parseResponse(string $body, string $contentType, array $operation, array $params, string $responseType): mixed
    {
        if (!in_array($responseType, ['auto', 'json', 'text'], true)) {
            throw new ClientException('responseType must be auto, json, or text', null, $operation['id']);
        }
        $format = null;
        foreach ($operation['params'] as $param) {
            if ($param['name'] === 'format') {
                $format = $param;
                break;
            }
        }
        $textFormats = array_values(array_filter($format['enum'] ?? [], static fn($value): bool => !in_array(strtolower((string) $value), ['json', 'application/json'], true)));
        $rawFormat = isset($params['format']) && in_array((string) $params['format'], array_map('strval', $textFormats), true);
        $jsonFormat = isset($params['format']) && in_array(strtolower((string) $params['format']), ['json', 'application/json'], true);
        $isJson = $jsonFormat || stripos($contentType, 'json') !== false || $operation['produces'] === ['application/json'];
        if ($responseType === 'text' || $rawFormat || ($responseType === 'auto' && !$isJson)) {
            return $body;
        }
        try {
            return json_decode($body, true, 512, JSON_THROW_ON_ERROR);
        } catch (\JsonException $exception) {
            throw new CrawloraException('Invalid JSON response from Crawlora: ' . $exception->getMessage(), null, $operation['id'], $body, $exception);
        }
    }
}
