package net.crawlora.fever;

import net.crawlora.Json;

import java.io.IOException;
import java.net.URI;
import java.net.URLEncoder;
import java.net.http.HttpClient;
import java.net.http.HttpRequest;
import java.net.http.HttpResponse;
import java.nio.charset.StandardCharsets;
import java.time.Duration;
import java.util.ArrayList;
import java.util.Collections;
import java.util.LinkedHashMap;
import java.util.List;
import java.util.Map;
import java.util.Objects;
import java.util.Set;
import java.util.TreeSet;

/** Client for the Fever endpoints hosted by Crawlora. */
public final class Client implements AutoCloseable {
    public static final String DEFAULT_BASE_URL = "https://api.crawlora.net/api/v1";
    public static final int OPERATION_COUNT = 8;
    public static final List<String> OPERATION_IDS = List.of(
            "fever-cities",
            "fever-feed",
            "fever-filters",
            "fever-plan",
            "fever-plan-places",
            "fever-plan-similar",
            "fever-plans",
            "fever-top-cities"
    );

    private static final Map<String, Operation> OPERATIONS;
    static {
        Map<String, Operation> operations = new LinkedHashMap<>();
        operations.put("fever-cities", new Operation("fever-cities", "GET", "/fever/cities", Map.ofEntries(Map.entry("query", new Param("query", "query", true, "string", List.of(), "csv")), Map.entry("locale", new Param("locale", "query", false, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("fever-feed", new Operation("fever-feed", "GET", "/fever/feed", Map.ofEntries(Map.entry("city_code", new Param("city_code", "query", true, "string", List.of(), "csv")), Map.entry("pill_id", new Param("pill_id", "query", false, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("fever-filters", new Operation("fever-filters", "GET", "/fever/filters", Map.ofEntries(Map.entry("city_code", new Param("city_code", "query", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("fever-plan", new Operation("fever-plan", "GET", "/fever/plan", Map.ofEntries(Map.entry("plan_id", new Param("plan_id", "query", true, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("fever-plan-places", new Operation("fever-plan-places", "GET", "/fever/plan-places", Map.ofEntries(Map.entry("plan_id", new Param("plan_id", "query", true, "integer", List.of(), "csv"))), List.of("application/json")));
        operations.put("fever-plan-similar", new Operation("fever-plan-similar", "GET", "/fever/plan-similar", Map.ofEntries(Map.entry("plan_id", new Param("plan_id", "query", true, "integer", List.of(), "csv")), Map.entry("city_code", new Param("city_code", "query", true, "string", List.of(), "csv"))), List.of("application/json")));
        operations.put("fever-plans", new Operation("fever-plans", "GET", "/fever/plans", Map.ofEntries(Map.entry("city_code", new Param("city_code", "query", true, "string", List.of(), "csv")), Map.entry("query", new Param("query", "query", false, "string", List.of(), "csv")), Map.entry("locale", new Param("locale", "query", false, "string", List.of(), "csv")), Map.entry("latitude", new Param("latitude", "query", false, "number", List.of(), "csv")), Map.entry("longitude", new Param("longitude", "query", false, "number", List.of(), "csv")), Map.entry("page", new Param("page", "query", false, "integer", List.of(), "csv")), Map.entry("page_size", new Param("page_size", "query", false, "integer", List.of(), "csv")), Map.entry("whatplanfilter_id", new Param("whatplanfilter_id", "query", false, "string", List.of(), "csv")), Map.entry("date_start", new Param("date_start", "query", false, "integer", List.of(), "csv")), Map.entry("date_end", new Param("date_end", "query", false, "integer", List.of(), "csv")), Map.entry("sort_type", new Param("sort_type", "query", false, "string", List.of("popularity", "price", "rating", "closest_session", "distance", "random", "id"), "csv")), Map.entry("ne_lat", new Param("ne_lat", "query", false, "number", List.of(), "csv")), Map.entry("ne_lng", new Param("ne_lng", "query", false, "number", List.of(), "csv")), Map.entry("sw_lat", new Param("sw_lat", "query", false, "number", List.of(), "csv")), Map.entry("sw_lng", new Param("sw_lng", "query", false, "number", List.of(), "csv"))), List.of("application/json")));
        operations.put("fever-top-cities", new Operation("fever-top-cities", "GET", "/fever/top-cities", Map.of(), List.of("application/json")));
        OPERATIONS = Collections.unmodifiableMap(operations);
    }

    private final String apiKey;
    private final String baseUrl;
    private final Duration timeout;
    private final HttpClient http;
    private volatile boolean closed;

    /** Create a client using Crawlora's hosted API and the default 30 second timeout. */
    public Client(String apiKey) {
        this(apiKey, DEFAULT_BASE_URL, Duration.ofSeconds(30));
    }

    /** Create a client with an explicit hosted API base URL and request timeout. */
    public Client(String apiKey, String baseUrl, Duration timeout) {
        if (apiKey == null || apiKey.isBlank()) throw new IllegalArgumentException("apiKey is required");
        if (baseUrl == null || baseUrl.isBlank()) throw new IllegalArgumentException("baseUrl is required");
        this.apiKey = apiKey;
        this.baseUrl = baseUrl.replaceAll("/+$", "");
        this.timeout = Objects.requireNonNull(timeout, "timeout");
        if (timeout.isZero() || timeout.isNegative()) throw new IllegalArgumentException("timeout must be positive");
        this.http = HttpClient.newBuilder().connectTimeout(timeout).build();
    }

    public String getBaseUrl() { return baseUrl; }
    public Duration getTimeout() { return timeout; }
    public int getOperationCount() { return OPERATION_COUNT; }
    public List<String> getOperationIds() { return OPERATION_IDS; }
    public static Map<String, Operation> operations() { return OPERATIONS; }

    /** Dispatch a selected operation by id. Parameters use the exact OpenAPI names. */
    public Object request(String operationId, Map<String, ?> params) {
        if (closed) throw new IllegalStateException("client is closed");
        Operation operation = OPERATIONS.get(operationId);
        if (operation == null) throw new IllegalArgumentException("unknown Fever operation: " + operationId);
        Map<String, ?> values = params == null ? Map.of() : params;
        boolean post = operation.method().equals("POST");
        Set<String> unknown = new TreeSet<>(values.keySet());
        unknown.removeAll(operation.params().keySet());
        // POST operations take their JSON body under the body parameter name or "body".
        if (post) {
            unknown.remove("body");
            unknown.remove(operation.bodyParam());
        }
        if (!unknown.isEmpty()) throw new IllegalArgumentException("unknown parameters for " + operationId + ": " + unknown);

        String path = operation.path();
        List<Map.Entry<String, String>> query = new ArrayList<>();
        for (Param param : operation.params().values()) {
            Object value = values.get(param.name());
            if (value == null) {
                if (param.required()) throw new IllegalArgumentException("missing required parameter: " + param.name());
                continue;
            }
            validateEnum(param, value);
            if (param.location().equals("path")) {
                path = path.replace("{" + param.name() + "}", pathEncode(value.toString()));
            } else {
                addQuery(query, param, value);
            }
        }
        if (path.matches(".*\\{[^}]+}.*")) throw new IllegalArgumentException("missing path parameter for " + operationId);
        StringBuilder url = new StringBuilder(baseUrl).append(path);
        for (int i = 0; i < query.size(); i++) {
            url.append(i == 0 ? '?' : '&').append(queryEncode(query.get(i).getKey()))
                    .append('=').append(queryEncode(query.get(i).getValue()));
        }
        HttpRequest.Builder builder = HttpRequest.newBuilder(URI.create(url.toString()))
                .timeout(timeout)
                .header("x-api-key", apiKey)
                .header("Accept", acceptHeader(operation));
        if (post) {
            Object body = values.get(operation.bodyParam());
            if (body == null) body = values.get("body");
            if (body == null) throw new IllegalArgumentException("missing request body for " + operationId);
            String payload = body instanceof String text ? text : Json.write(body);
            builder.header("Content-Type", "application/json")
                    .POST(HttpRequest.BodyPublishers.ofString(payload, StandardCharsets.UTF_8));
        } else {
            builder.GET();
        }
        HttpRequest request = builder.build();
        try {
            HttpResponse<String> response = http.send(request, HttpResponse.BodyHandlers.ofString(StandardCharsets.UTF_8));
            String body = response.body();
            String contentType = response.headers().firstValue("content-type").orElse("").toLowerCase();
            Object parsed = body;
            if (contentType.contains("application/json") && !body.isEmpty()) {
                try { parsed = Json.parse(body); }
                catch (RuntimeException error) { throw new CrawloraException("Crawlora returned invalid JSON", error); }
            }
            if (response.statusCode() < 200 || response.statusCode() >= 300) {
                String message = "Crawlora request failed with HTTP " + response.statusCode();
                if (parsed instanceof Map<?, ?> map && map.get("msg") != null) message = map.get("msg").toString();
                throw new CrawloraException(message, response.statusCode(), parsed);
            }
            return parsed;
        } catch (InterruptedException error) {
            Thread.currentThread().interrupt();
            throw new CrawloraException("Crawlora request interrupted", error);
        } catch (IOException error) {
            throw new CrawloraException("Crawlora network request failed", error);
        }
    }

    public Object cities(Map<String, ?> params) { return request("fever-cities", params); }
    public Object feed(Map<String, ?> params) { return request("fever-feed", params); }
    public Object filters(Map<String, ?> params) { return request("fever-filters", params); }
    public Object plan(Map<String, ?> params) { return request("fever-plan", params); }
    public Object planPlaces(Map<String, ?> params) { return request("fever-plan-places", params); }
    public Object planSimilar(Map<String, ?> params) { return request("fever-plan-similar", params); }
    public Object plans(Map<String, ?> params) { return request("fever-plans", params); }
    public Object topCities(Map<String, ?> params) { return request("fever-top-cities", params); }

    private static String acceptHeader(Operation operation) {
        return operation.produces().isEmpty() ? "application/json" : String.join(", ", operation.produces());
    }

    private static void validateEnum(Param param, Object value) {
        if (param.enumValues().isEmpty()) return;
        for (Object item : items(value)) {
            if (!param.enumValues().contains(String.valueOf(item))) {
                throw new IllegalArgumentException("invalid " + param.name() + ": expected one of " + param.enumValues());
            }
        }
    }

    private static void addQuery(List<Map.Entry<String, String>> query, Param param, Object value) {
        List<?> values = items(value);
        String delimiter = switch (param.collectionFormat()) {
            case "ssv" -> " ";
            case "tsv" -> "\t";
            case "pipes" -> "|";
            default -> ",";
        };
        if (value instanceof Iterable<?> || value.getClass().isArray()) {
            String joined = String.join(delimiter, values.stream().map(String::valueOf).toList());
            query.add(Map.entry(param.name(), joined));
        } else {
            query.add(Map.entry(param.name(), String.valueOf(value)));
        }
    }

    private static List<?> items(Object value) {
        if (value instanceof Iterable<?> iterable) {
            List<Object> result = new ArrayList<>();
            iterable.forEach(result::add);
            return result;
        }
        if (value != null && value.getClass().isArray()) {
            int length = java.lang.reflect.Array.getLength(value);
            List<Object> result = new ArrayList<>(length);
            for (int i = 0; i < length; i++) result.add(java.lang.reflect.Array.get(value, i));
            return result;
        }
        return List.of(value);
    }

    private static String pathEncode(String value) {
        return URLEncoder.encode(value, StandardCharsets.UTF_8).replace("+", "%20");
    }

    private static String queryEncode(String value) {
        return URLEncoder.encode(value, StandardCharsets.UTF_8);
    }

    @Override public void close() { closed = true; }
}
