# Crawlora Fever JavaScript Client Operations

Generated from `openapi/public.json`. Deprecated, admin, and internal operations are excluded from this SDK contract.

Total operations: `8`

| Group | SDK method | Operation ID | HTTP | Params | Auth | Response | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- |
| fever | `fever.cities` | `fever-cities` | `GET /fever/cities` | `query` (query string required)<br>`locale` (query string) | `ApiKeyAuth` | `FeverCitiesResponse` |  |
| fever | `fever.feed` | `fever-feed` | `GET /fever/feed` | `city_code` (query string required)<br>`pill_id` (query string) | `ApiKeyAuth` | `FeverFeedResponse` |  |
| fever | `fever.filters` | `fever-filters` | `GET /fever/filters` | `city_code` (query string required) | `ApiKeyAuth` | `FeverFiltersResponse` |  |
| fever | `fever.plan` | `fever-plan` | `GET /fever/plan` | `plan_id` (query number required) | `ApiKeyAuth` | `FeverPlanResponse` |  |
| fever | `fever.planPlaces` | `fever-plan-places` | `GET /fever/plan-places` | `plan_id` (query number required) | `ApiKeyAuth` | `FeverPlanPlacesResponse` |  |
| fever | `fever.planSimilar` | `fever-plan-similar` | `GET /fever/plan-similar` | `plan_id` (query number required)<br>`city_code` (query string required) | `ApiKeyAuth` | `FeverPlanSimilarResponse` |  |
| fever | `fever.plans` | `fever-plans` | `GET /fever/plans` | `city_code` (query string required)<br>`query` (query string)<br>`locale` (query string)<br>`latitude` (query number)<br>`longitude` (query number)<br>`page` (query number)<br>`page_size` (query number)<br>`whatplanfilter_id` (query string)<br>`date_start` (query number)<br>`date_end` (query number)<br>`sort_type` (query "popularity" \| "price" \| "rating" \| "closest_session" \| "distance" \| "random" \| "id")<br>`ne_lat` (query number)<br>`ne_lng` (query number)<br>`sw_lat` (query number)<br>`sw_lng` (query number) | `ApiKeyAuth` | `FeverPlansResponse` |  |
| fever | `fever.topCities` | `fever-top-cities` | `GET /fever/top-cities` | none | `ApiKeyAuth` | `FeverTopCitiesResponse` |  |
