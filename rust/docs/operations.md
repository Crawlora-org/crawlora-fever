# Crawlora Fever Rust SDK Operations

Generated from `openapi/public.json`. Deprecated, admin, and internal operations are excluded from this SDK contract.

Total operations: `8`

| Group | SDK method | Operation ID | HTTP | Params | Auth | Response | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- |
| fever | `fever.cities` | `fever-cities` | `GET /fever/cities` | `query` (query String required)<br>`locale` (query String) | `ApiKeyAuth` | `FeverCitiesResponse` |  |
| fever | `fever.feed` | `fever-feed` | `GET /fever/feed` | `city_code` (query String required)<br>`pill_id` (query String) | `ApiKeyAuth` | `FeverFeedResponse` |  |
| fever | `fever.filters` | `fever-filters` | `GET /fever/filters` | `city_code` (query String required) | `ApiKeyAuth` | `FeverFiltersResponse` |  |
| fever | `fever.plan` | `fever-plan` | `GET /fever/plan` | `plan_id` (query i64 required) | `ApiKeyAuth` | `FeverPlanResponse` |  |
| fever | `fever.plan_places` | `fever-plan-places` | `GET /fever/plan-places` | `plan_id` (query i64 required) | `ApiKeyAuth` | `FeverPlanPlacesResponse` |  |
| fever | `fever.plan_similar` | `fever-plan-similar` | `GET /fever/plan-similar` | `plan_id` (query i64 required)<br>`city_code` (query String required) | `ApiKeyAuth` | `FeverPlanSimilarResponse` |  |
| fever | `fever.plans` | `fever-plans` | `GET /fever/plans` | `city_code` (query String required)<br>`query` (query String)<br>`locale` (query String)<br>`latitude` (query f64)<br>`longitude` (query f64)<br>`page` (query i64)<br>`page_size` (query i64)<br>`whatplanfilter_id` (query String)<br>`date_start` (query i64)<br>`date_end` (query i64)<br>`sort_type` (query String enum{popularity, price, rating, closest_session, distance, random, id})<br>`ne_lat` (query f64)<br>`ne_lng` (query f64)<br>`sw_lat` (query f64)<br>`sw_lng` (query f64) | `ApiKeyAuth` | `FeverPlansResponse` |  |
| fever | `fever.top_cities` | `fever-top-cities` | `GET /fever/top-cities` | none | `ApiKeyAuth` | `FeverTopCitiesResponse` |  |
