from __future__ import annotations

import sys
from typing import Any, Callable, Iterable, Iterator, Literal, Mapping, overload

if sys.version_info >= (3, 11):
    from typing import NotRequired, Required, TypedDict, Unpack
else:
    from typing_extensions import NotRequired, Required, TypedDict, Unpack

ResponseType = Literal["auto", "json", "text", "stream"]

class CrawloraError(Exception):
    status: int
    code: int | None
    body: Any
    raw_body: str
    headers: Mapping[str, str]
    request_id: str | None
    def __init__(self, message: str, *, status: int = ..., code: int | None = ..., body: Any = ..., raw_body: str = ..., headers: Mapping[str, str] | None = ..., request_id: str | None = ..., cause: BaseException | None = ...) -> None: ...

class CrawloraClientError(CrawloraError): ...
class CrawloraServerError(CrawloraError): ...
class CrawloraNetworkError(CrawloraError): ...

class _RequestOptions(TypedDict, total=False):
    _response_type: ResponseType
    _timeout: float
    _headers: Mapping[str, str]

ModelAppResponse = TypedDict('ModelAppResponse', {
    'code': NotRequired[int],
    'data': NotRequired[Any],
    'msg': NotRequired[Any],
}, total=False)

ModelFeverTopCitiesResponseDoc = TypedDict('ModelFeverTopCitiesResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelFeverTopCitiesResponse],
    'msg': NotRequired[str],
}, total=False)

ModelFeverTopCitiesResponse = TypedDict('ModelFeverTopCitiesResponse', {
    'cities': NotRequired[list[ModelFeverCity]],
}, total=False)

ModelFeverCity = TypedDict('ModelFeverCity', {
    'city_code': NotRequired[str],
    'city_id': NotRequired[int],
    'city_name': NotRequired[str],
    'country_code': NotRequired[str],
    'country_name': NotRequired[str],
    'hidden': NotRequired[bool],
    'is_top_city': NotRequired[bool],
    'language': NotRequired[str],
    'latitude': NotRequired[float],
    'location_id': NotRequired[dict[str, Any]],
    'longitude': NotRequired[float],
    'region_abbreviation': NotRequired[str],
    'slug': NotRequired[str],
    'slug_language': NotRequired[str],
    'thumbnail_url': NotRequired[str],
}, total=False)

ModelFeverPlansResponseDoc = TypedDict('ModelFeverPlansResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelFeverPlansResponse],
    'msg': NotRequired[str],
}, total=False)

ModelFeverPlansResponse = TypedDict('ModelFeverPlansResponse', {
    'bounds': NotRequired[ModelFeverPlanBounds],
    'count': NotRequired[int],
    'date_end': NotRequired[int],
    'date_start': NotRequired[int],
    'has_next_page': NotRequired[bool],
    'has_previous_page': NotRequired[bool],
    'locale': NotRequired[str],
    'page': NotRequired[int],
    'page_size': NotRequired[int],
    'plans': NotRequired[list[ModelFeverPlan]],
    'query': NotRequired[str],
    'requested_city_code': NotRequired[str],
    'sort_type': NotRequired[str],
    'whatplanfilter_id': NotRequired[str],
}, total=False)

ModelFeverPlan = TypedDict('ModelFeverPlan', {
    'city_code': NotRequired[str],
    'city_name': NotRequired[str],
    'cover_image_url': NotRequired[str],
    'distance_km': NotRequired[float],
    'id': NotRequired[int],
    'location_name': NotRequired[str],
    'location_type': NotRequired[str],
    'name': NotRequired[str],
    'next_available_session_times': NotRequired[list[str]],
    'next_session_label': NotRequired[str],
    'price': NotRequired[ModelFeverPriceInfo],
    'rating': NotRequired[float],
    'rating_count': NotRequired[int],
    'timezone': NotRequired[str],
    'translation_languages': NotRequired[list[str]],
    'url': NotRequired[str],
    'venue_ids': NotRequired[list[int]],
}, total=False)

ModelFeverPriceInfo = TypedDict('ModelFeverPriceInfo', {
    'amount': NotRequired[float],
    'currency': NotRequired[str],
    'hidden': NotRequired[bool],
    'max_amount': NotRequired[float],
    'strikethrough_amount': NotRequired[float],
    'strikethrough_discount': NotRequired[float],
    'type': NotRequired[str],
}, total=False)

ModelFeverPlanBounds = TypedDict('ModelFeverPlanBounds', {
    'ne_lat': NotRequired[float],
    'ne_lng': NotRequired[float],
    'sw_lat': NotRequired[float],
    'sw_lng': NotRequired[float],
}, total=False)

ModelFeverPlanSimilarResponseDoc = TypedDict('ModelFeverPlanSimilarResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelFeverPlanSimilarResponse],
    'msg': NotRequired[str],
}, total=False)

ModelFeverPlanSimilarResponse = TypedDict('ModelFeverPlanSimilarResponse', {
    'city_code': NotRequired[str],
    'count': NotRequired[int],
    'extras': NotRequired[dict[str, Any]],
    'plan_id': NotRequired[int],
    'plans': NotRequired[list[ModelFeverSimilarPlan]],
}, total=False)

ModelFeverSimilarPlan = TypedDict('ModelFeverSimilarPlan', {
    'base_locale': NotRequired[str],
    'cover_image_url': NotRequired[str],
    'first_active_session_date': NotRequired[str],
    'has_available_tickets': NotRequired[bool],
    'has_multiple_venues': NotRequired[bool],
    'id': NotRequired[int],
    'is_giveaway': NotRequired[bool],
    'is_timeless': NotRequired[bool],
    'label': NotRequired[ModelFeverPlanLabel],
    'last_active_session_date': NotRequired[str],
    'location_hidden': NotRequired[bool],
    'location_name': NotRequired[str],
    'location_type': NotRequired[str],
    'name': NotRequired[str],
    'price': NotRequired[ModelFeverSimilarPrice],
    'price_hidden': NotRequired[bool],
    'rating': NotRequired[float],
    'rating_count': NotRequired[int],
    'rating_hidden': NotRequired[bool],
    'show_is_new_label': NotRequired[bool],
    'translation_languages': NotRequired[list[str]],
    'urgency': NotRequired[bool],
    'url': NotRequired[str],
}, total=False)

ModelFeverSimilarPrice = TypedDict('ModelFeverSimilarPrice', {
    'amount': NotRequired[float],
    'currency': NotRequired[str],
    'hidden': NotRequired[bool],
    'max_amount': NotRequired[float],
    'strikethrough_amount': NotRequired[float],
    'strikethrough_discount': NotRequired[float],
    'type': NotRequired[str],
}, total=False)

ModelFeverPlanLabel = TypedDict('ModelFeverPlanLabel', {
    'background_color': NotRequired[str],
    'border_color': NotRequired[str],
    'text': NotRequired[str],
    'text_color': NotRequired[str],
}, total=False)

ModelFeverPlanPlacesResponseDoc = TypedDict('ModelFeverPlanPlacesResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelFeverPlanPlacesResponse],
    'msg': NotRequired[str],
}, total=False)

ModelFeverPlanPlacesResponse = TypedDict('ModelFeverPlanPlacesResponse', {
    'count': NotRequired[int],
    'places': NotRequired[list[ModelFeverPlacePreview]],
    'plan_id': NotRequired[int],
}, total=False)

ModelFeverPlacePreview = TypedDict('ModelFeverPlacePreview', {
    'description': NotRequired[str],
    'images': NotRequired[list[str]],
    'name': NotRequired[str],
    'venue_id': NotRequired[int],
}, total=False)

ModelFeverPlanResponseDoc = TypedDict('ModelFeverPlanResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelFeverPlanResponse],
    'msg': NotRequired[str],
}, total=False)

ModelFeverPlanResponse = TypedDict('ModelFeverPlanResponse', {
    'available_locales': NotRequired[list[str]],
    'base_locale': NotRequired[str],
    'cancellation_policy': NotRequired[dict[str, Any]],
    'categories': NotRequired[list[str]],
    'category': NotRequired[str],
    'city_available_locales': NotRequired[list[str]],
    'city_code': NotRequired[str],
    'city_country_iso_code': NotRequired[str],
    'city_slug': NotRequired[str],
    'city_slug_lang': NotRequired[str],
    'city_standard_id': NotRequired[int],
    'custom_labels': NotRequired[dict[str, Any]],
    'description': NotRequired[str],
    'exchange_policy': NotRequired[dict[str, Any]],
    'extras': NotRequired[dict[str, Any]],
    'first_active_session_date': NotRequired[str],
    'first_session_date': NotRequired[str],
    'gallery': NotRequired[list[str]],
    'gallery_layout': NotRequired[str],
    'has_multiple_sessions': NotRequired[bool],
    'has_seasons': NotRequired[bool],
    'id': NotRequired[int],
    'immersive': NotRequired[dict[str, Any]],
    'immersive_url': NotRequired[str],
    'is_timeless': NotRequired[bool],
    'is_urgent': NotRequired[bool],
    'last_active_session_date': NotRequired[str],
    'last_session_date': NotRequired[str],
    'link_out_info': NotRequired[dict[str, Any]],
    'logo_url': NotRequired[str],
    'media_gallery': NotRequired[dict[str, Any]],
    'meta': NotRequired[dict[str, Any]],
    'name': NotRequired[str],
    'places': NotRequired[list[ModelFeverVenue]],
    'plan_metadata': NotRequired[dict[str, Any]],
    'presentation_settings': NotRequired[dict[str, Any]],
    'price': NotRequired[ModelFeverPriceInfo],
    'rating': NotRequired[float],
    'rating_count': NotRequired[int],
    'season_pass_plan_id': NotRequired[int],
    'taxonomy_term_ids': NotRequired[list[int]],
    'timeless_validity_message': NotRequired[str],
    'translation_languages': NotRequired[list[str]],
    'type': NotRequired[str],
    'url': NotRequired[str],
    'youtube_id': NotRequired[str],
}, total=False)

ModelFeverVenue = TypedDict('ModelFeverVenue', {
    'address': NotRequired[str],
    'displayed_venue_id': NotRequired[int],
    'has_place_page': NotRequired[bool],
    'id': NotRequired[int],
    'is_hidden': NotRequired[bool],
    'latitude': NotRequired[float],
    'locale': NotRequired[str],
    'longitude': NotRequired[float],
    'metro_stations': NotRequired[dict[str, Any]],
    'name': NotRequired[str],
    'signed_map_url': NotRequired[str],
    'slug': NotRequired[str],
}, total=False)

ModelFeverFiltersResponseDoc = TypedDict('ModelFeverFiltersResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelFeverFiltersResponse],
    'msg': NotRequired[str],
}, total=False)

ModelFeverFiltersResponse = TypedDict('ModelFeverFiltersResponse', {
    'city_code': NotRequired[str],
    'what': NotRequired[list[ModelFeverFilterValue]],
    'when': NotRequired[list[ModelFeverFilterValue]],
    'where': NotRequired[list[ModelFeverFilterValue]],
}, total=False)

ModelFeverFilterValue = TypedDict('ModelFeverFilterValue', {
    'category_url': NotRequired[str],
    'disallow_indexing': NotRequired[bool],
    'id': NotRequired[str],
    'photo': NotRequired[str],
    'related_filter': NotRequired[dict[str, Any]],
    'slug': NotRequired[str],
    'title': NotRequired[str],
}, total=False)

ModelFeverFeedResponseDoc = TypedDict('ModelFeverFeedResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelFeverFeedResponse],
    'msg': NotRequired[str],
}, total=False)

ModelFeverFeedResponse = TypedDict('ModelFeverFeedResponse', {
    'city_code': NotRequired[str],
    'pill_id': NotRequired[str],
    'pills': NotRequired[list[ModelFeverFeedPill]],
    'row_count': NotRequired[int],
    'rows': NotRequired[list[ModelFeverFeedRow]],
}, total=False)

ModelFeverFeedRow = TypedDict('ModelFeverFeedRow', {
    'carousel_type': NotRequired[str],
    'index': NotRequired[int],
    'is_multicity': NotRequired[bool],
    'subtype': NotRequired[str],
    'title': NotRequired[str],
    'whatplanfilter_id': NotRequired[str],
}, total=False)

ModelFeverFeedPill = TypedDict('ModelFeverFeedPill', {
    'id': NotRequired[str],
    'label': NotRequired[str],
}, total=False)

ModelFeverCitiesResponseDoc = TypedDict('ModelFeverCitiesResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelFeverCitiesResponse],
    'msg': NotRequired[str],
}, total=False)

ModelFeverCitiesResponse = TypedDict('ModelFeverCitiesResponse', {
    'groups': NotRequired[list[ModelFeverCityGroup]],
    'has_results': NotRequired[bool],
    'locale': NotRequired[str],
    'query': NotRequired[str],
}, total=False)

ModelFeverCityGroup = TypedDict('ModelFeverCityGroup', {
    'cities': NotRequired[list[ModelFeverCity]],
    'count': NotRequired[int],
    'name': NotRequired[str],
    'type': NotRequired[str],
}, total=False)

FeverCitiesResponse = ModelFeverCitiesResponseDoc
FeverCitiesParams = TypedDict('FeverCitiesParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'query': Required[str],
    'locale': NotRequired[str],
}, total=False)

FeverFeedResponse = ModelFeverFeedResponseDoc
FeverFeedParams = TypedDict('FeverFeedParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'city_code': Required[str],
    'pill_id': NotRequired[str],
}, total=False)

FeverFiltersResponse = ModelFeverFiltersResponseDoc
FeverFiltersParams = TypedDict('FeverFiltersParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'city_code': Required[str],
}, total=False)

FeverPlanResponse = ModelFeverPlanResponseDoc
FeverPlanParams = TypedDict('FeverPlanParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'plan_id': Required[int],
}, total=False)

FeverPlanPlacesResponse = ModelFeverPlanPlacesResponseDoc
FeverPlanPlacesParams = TypedDict('FeverPlanPlacesParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'plan_id': Required[int],
}, total=False)

FeverPlanSimilarResponse = ModelFeverPlanSimilarResponseDoc
FeverPlanSimilarParams = TypedDict('FeverPlanSimilarParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'plan_id': Required[int],
    'city_code': Required[str],
}, total=False)

FeverPlansResponse = ModelFeverPlansResponseDoc
FeverPlansParams = TypedDict('FeverPlansParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'city_code': Required[str],
    'query': NotRequired[str],
    'locale': NotRequired[str],
    'latitude': NotRequired[float],
    'longitude': NotRequired[float],
    'page': NotRequired[int],
    'page_size': NotRequired[int],
    'whatplanfilter_id': NotRequired[str],
    'date_start': NotRequired[int],
    'date_end': NotRequired[int],
    'sort_type': NotRequired[Literal['popularity', 'price', 'rating', 'closest_session', 'distance', 'random', 'id']],
    'ne_lat': NotRequired[float],
    'ne_lng': NotRequired[float],
    'sw_lat': NotRequired[float],
    'sw_lng': NotRequired[float],
}, total=False)

FeverTopCitiesResponse = ModelFeverTopCitiesResponseDoc
FeverTopCitiesParams = TypedDict('FeverTopCitiesParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
}, total=False)

class FeverGroup:
    @overload
    def cities(self, **params: Unpack[FeverCitiesStreamParams]) -> BinaryIO: ...
    @overload
    def cities(self, **params: Unpack[FeverCitiesTextResponseParams]) -> str: ...
    @overload
    def cities(self, **params: Unpack[FeverCitiesDefaultParams]) -> FeverCitiesResponse: ...
    @overload
    def feed(self, **params: Unpack[FeverFeedStreamParams]) -> BinaryIO: ...
    @overload
    def feed(self, **params: Unpack[FeverFeedTextResponseParams]) -> str: ...
    @overload
    def feed(self, **params: Unpack[FeverFeedDefaultParams]) -> FeverFeedResponse: ...
    @overload
    def filters(self, **params: Unpack[FeverFiltersStreamParams]) -> BinaryIO: ...
    @overload
    def filters(self, **params: Unpack[FeverFiltersTextResponseParams]) -> str: ...
    @overload
    def filters(self, **params: Unpack[FeverFiltersDefaultParams]) -> FeverFiltersResponse: ...
    @overload
    def plan(self, **params: Unpack[FeverPlanStreamParams]) -> BinaryIO: ...
    @overload
    def plan(self, **params: Unpack[FeverPlanTextResponseParams]) -> str: ...
    @overload
    def plan(self, **params: Unpack[FeverPlanDefaultParams]) -> FeverPlanResponse: ...
    @overload
    def plan_places(self, **params: Unpack[FeverPlanPlacesStreamParams]) -> BinaryIO: ...
    @overload
    def plan_places(self, **params: Unpack[FeverPlanPlacesTextResponseParams]) -> str: ...
    @overload
    def plan_places(self, **params: Unpack[FeverPlanPlacesDefaultParams]) -> FeverPlanPlacesResponse: ...
    @overload
    def plan_similar(self, **params: Unpack[FeverPlanSimilarStreamParams]) -> BinaryIO: ...
    @overload
    def plan_similar(self, **params: Unpack[FeverPlanSimilarTextResponseParams]) -> str: ...
    @overload
    def plan_similar(self, **params: Unpack[FeverPlanSimilarDefaultParams]) -> FeverPlanSimilarResponse: ...
    @overload
    def plans(self, **params: Unpack[FeverPlansStreamParams]) -> BinaryIO: ...
    @overload
    def plans(self, **params: Unpack[FeverPlansTextResponseParams]) -> str: ...
    @overload
    def plans(self, **params: Unpack[FeverPlansDefaultParams]) -> FeverPlansResponse: ...
    @overload
    def top_cities(self, **params: Unpack[FeverTopCitiesStreamParams]) -> BinaryIO: ...
    @overload
    def top_cities(self, **params: Unpack[FeverTopCitiesTextResponseParams]) -> str: ...
    @overload
    def top_cities(self, **params: Unpack[FeverTopCitiesDefaultParams]) -> FeverTopCitiesResponse: ...

OperationId = Literal[
    'fever-cities',
    'fever-feed',
    'fever-filters',
    'fever-plan',
    'fever-plan-places',
    'fever-plan-similar',
    'fever-plans',
    'fever-top-cities',
]

class CrawloraClient:
    fever: FeverGroup
    api_key: str
    jwt_token: str
    base_url: str
    timeout: float
    retries: int
    retry_delay: float
    max_retry_delay: float
    retry_statuses: frozenset[int] | None
    retry_predicate: Callable[[int, BaseException | None], bool] | None
    on_retry: Callable[[int, BaseException, float], None] | None
    request_id: bool
    idempotency_keys: bool
    rate_limit: float | None
    max_concurrency: int | None
    logger: Callable[[Mapping[str, Any]], None] | None
    before_request: list[Callable[[dict[str, Any]], None]]
    after_response: list[Callable[[str, int, Mapping[str, str], Any], Any]]
    headers: dict[str, str]
    user_agent: str
    def _is_retryable(self, status: int, exc: BaseException | None) -> bool: ...
    def _compute_retry_delay(self, attempt: int, headers: Mapping[str, str]) -> float: ...
    def _log(self, event: Mapping[str, Any]) -> None: ...
    def __init__(
        self,
        *,
        api_key: str | None = ...,
        jwt_token: str | None = ...,
        base_url: str | None = ...,
        timeout: float = ...,
        retries: int = ...,
        retry_delay: float = ...,
        max_retry_delay: float = ...,
        retry_statuses: Iterable[int] | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
        on_retry: Callable[[int, BaseException, float], None] | None = ...,
        request_id: bool = ...,
        idempotency_keys: bool = ...,
        rate_limit: float | None = ...,
        max_concurrency: int | None = ...,
        logger: Callable[[Mapping[str, Any]], None] | None = ...,
        before_request: Callable[[dict[str, Any]], None] | Iterable[Callable[[dict[str, Any]], None]] | None = ...,
        after_response: Callable[[str, int, Mapping[str, str], Any], Any] | Iterable[Callable[[str, int, Mapping[str, str], Any], Any]] | None = ...,
        headers: Mapping[str, str] | None = ...,
        user_agent: str | None = ...,
        transport: Callable[..., Any] | None = ...,
    ) -> None: ...
    def close(self) -> None: ...
    def __enter__(self) -> CrawloraClient: ...
    def __exit__(self, *exc: Any) -> None: ...
    def paginate(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        page_param: str | None = ...,
        cursor_param: str | None = ...,
        next_cursor: Callable[[Any], Any] | None = ...,
        start: Any = ...,
        step: int = ...,
        max_pages: int | None = ...,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
    ) -> Iterator[Any]: ...
    def paginate_items(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        items: Callable[[Any], Any] | None = ...,
        page_param: str | None = ...,
        cursor_param: str | None = ...,
        next_cursor: Callable[[Any], Any] | None = ...,
        start: Any = ...,
        step: int = ...,
        max_pages: int | None = ...,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
    ) -> Iterator[Any]: ...
    @overload
    def operation(
        self,
        operation_id: Literal['fever-cities'],
        params: FeverCitiesParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> FeverCitiesResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['fever-feed'],
        params: FeverFeedParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> FeverFeedResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['fever-filters'],
        params: FeverFiltersParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> FeverFiltersResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['fever-plan'],
        params: FeverPlanParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> FeverPlanResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['fever-plan-places'],
        params: FeverPlanPlacesParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> FeverPlanPlacesResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['fever-plan-similar'],
        params: FeverPlanSimilarParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> FeverPlanSimilarResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['fever-plans'],
        params: FeverPlansParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> FeverPlansResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['fever-top-cities'],
        params: FeverTopCitiesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> FeverTopCitiesResponse: ...
    @overload
    def operation(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Any: ...
    @overload
    def request(
        self,
        operation_id: Literal['fever-cities'],
        params: FeverCitiesParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> FeverCitiesResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['fever-feed'],
        params: FeverFeedParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> FeverFeedResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['fever-filters'],
        params: FeverFiltersParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> FeverFiltersResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['fever-plan'],
        params: FeverPlanParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> FeverPlanResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['fever-plan-places'],
        params: FeverPlanPlacesParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> FeverPlanPlacesResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['fever-plan-similar'],
        params: FeverPlanSimilarParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> FeverPlanSimilarResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['fever-plans'],
        params: FeverPlansParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> FeverPlansResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['fever-top-cities'],
        params: FeverTopCitiesParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> FeverTopCitiesResponse: ...
    @overload
    def request(
        self,
        operation_id: str,
        params: Mapping[str, Any] | None = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> Any: ...

VERSION: str

# Internal helpers reused by the async client; not part of the public API.
def _build_request(base_url: str, operation: Mapping[str, Any], params: dict[str, Any]) -> tuple[Any, Any, dict[str, str]]: ...
def _merge_headers(*sources: Mapping[str, str]) -> dict[str, str]: ...
def _auth_headers(security: list[str], api_key: str, jwt_token: str) -> dict[str, str]: ...
def _ensure_request_id(headers: dict[str, str]) -> str: ...
def _header_value(headers: Mapping[str, str], name: str) -> str: ...
def _parse_response(body: bytes, content_type: str, response_type: str) -> Any: ...
def _validate_response_type(response_type: str) -> ResponseType: ...
def _api_error_class(status: int) -> type[CrawloraError]: ...
def _run_before_request(hooks: list[Any], ctx: dict[str, Any]) -> None: ...
def _run_after_response(hooks: list[Any], operation_id: Any, status: int, headers: Mapping[str, str], body: Any) -> Any: ...
def _allowed_params(operation_id: str) -> set[str]: ...

from typing import BinaryIO

class AsyncCrawloraClient:
    def __init__(self, **kwargs: Any) -> None: ...
    async def aclose(self) -> None: ...
    async def __aenter__(self) -> AsyncCrawloraClient: ...
    async def __aexit__(self, *exc: Any) -> None: ...
    async def request(self, operation_id: str, params: Mapping[str, Any] | None = ..., *, response_type: ResponseType = ..., timeout: float | None = ..., headers: Mapping[str, str] | None = ..., retries: int | None = ..., retry_predicate: Callable[[int, BaseException | None], bool] | None = ...) -> Any: ...

class FeverClient(CrawloraClient):
    def __enter__(self) -> FeverClient: ...
    @overload
    def cities(self, **params: Unpack[FeverCitiesStreamParams]) -> BinaryIO: ...
    @overload
    def cities(self, **params: Unpack[FeverCitiesTextResponseParams]) -> str: ...
    @overload
    def cities(self, **params: Unpack[FeverCitiesDefaultParams]) -> FeverCitiesResponse: ...
    @overload
    def feed(self, **params: Unpack[FeverFeedStreamParams]) -> BinaryIO: ...
    @overload
    def feed(self, **params: Unpack[FeverFeedTextResponseParams]) -> str: ...
    @overload
    def feed(self, **params: Unpack[FeverFeedDefaultParams]) -> FeverFeedResponse: ...
    @overload
    def filters(self, **params: Unpack[FeverFiltersStreamParams]) -> BinaryIO: ...
    @overload
    def filters(self, **params: Unpack[FeverFiltersTextResponseParams]) -> str: ...
    @overload
    def filters(self, **params: Unpack[FeverFiltersDefaultParams]) -> FeverFiltersResponse: ...
    @overload
    def plan(self, **params: Unpack[FeverPlanStreamParams]) -> BinaryIO: ...
    @overload
    def plan(self, **params: Unpack[FeverPlanTextResponseParams]) -> str: ...
    @overload
    def plan(self, **params: Unpack[FeverPlanDefaultParams]) -> FeverPlanResponse: ...
    @overload
    def plan_places(self, **params: Unpack[FeverPlanPlacesStreamParams]) -> BinaryIO: ...
    @overload
    def plan_places(self, **params: Unpack[FeverPlanPlacesTextResponseParams]) -> str: ...
    @overload
    def plan_places(self, **params: Unpack[FeverPlanPlacesDefaultParams]) -> FeverPlanPlacesResponse: ...
    @overload
    def plan_similar(self, **params: Unpack[FeverPlanSimilarStreamParams]) -> BinaryIO: ...
    @overload
    def plan_similar(self, **params: Unpack[FeverPlanSimilarTextResponseParams]) -> str: ...
    @overload
    def plan_similar(self, **params: Unpack[FeverPlanSimilarDefaultParams]) -> FeverPlanSimilarResponse: ...
    @overload
    def plans(self, **params: Unpack[FeverPlansStreamParams]) -> BinaryIO: ...
    @overload
    def plans(self, **params: Unpack[FeverPlansTextResponseParams]) -> str: ...
    @overload
    def plans(self, **params: Unpack[FeverPlansDefaultParams]) -> FeverPlansResponse: ...
    @overload
    def top_cities(self, **params: Unpack[FeverTopCitiesStreamParams]) -> BinaryIO: ...
    @overload
    def top_cities(self, **params: Unpack[FeverTopCitiesTextResponseParams]) -> str: ...
    @overload
    def top_cities(self, **params: Unpack[FeverTopCitiesDefaultParams]) -> FeverTopCitiesResponse: ...

class AsyncFeverClient(AsyncCrawloraClient):
    async def __aenter__(self) -> AsyncFeverClient: ...
    fever: _AsyncFeverGroup
    @overload
    async def cities(self, **params: Unpack[FeverCitiesStreamParams]) -> BinaryIO: ...
    @overload
    async def cities(self, **params: Unpack[FeverCitiesTextResponseParams]) -> str: ...
    @overload
    async def cities(self, **params: Unpack[FeverCitiesDefaultParams]) -> FeverCitiesResponse: ...
    @overload
    async def feed(self, **params: Unpack[FeverFeedStreamParams]) -> BinaryIO: ...
    @overload
    async def feed(self, **params: Unpack[FeverFeedTextResponseParams]) -> str: ...
    @overload
    async def feed(self, **params: Unpack[FeverFeedDefaultParams]) -> FeverFeedResponse: ...
    @overload
    async def filters(self, **params: Unpack[FeverFiltersStreamParams]) -> BinaryIO: ...
    @overload
    async def filters(self, **params: Unpack[FeverFiltersTextResponseParams]) -> str: ...
    @overload
    async def filters(self, **params: Unpack[FeverFiltersDefaultParams]) -> FeverFiltersResponse: ...
    @overload
    async def plan(self, **params: Unpack[FeverPlanStreamParams]) -> BinaryIO: ...
    @overload
    async def plan(self, **params: Unpack[FeverPlanTextResponseParams]) -> str: ...
    @overload
    async def plan(self, **params: Unpack[FeverPlanDefaultParams]) -> FeverPlanResponse: ...
    @overload
    async def plan_places(self, **params: Unpack[FeverPlanPlacesStreamParams]) -> BinaryIO: ...
    @overload
    async def plan_places(self, **params: Unpack[FeverPlanPlacesTextResponseParams]) -> str: ...
    @overload
    async def plan_places(self, **params: Unpack[FeverPlanPlacesDefaultParams]) -> FeverPlanPlacesResponse: ...
    @overload
    async def plan_similar(self, **params: Unpack[FeverPlanSimilarStreamParams]) -> BinaryIO: ...
    @overload
    async def plan_similar(self, **params: Unpack[FeverPlanSimilarTextResponseParams]) -> str: ...
    @overload
    async def plan_similar(self, **params: Unpack[FeverPlanSimilarDefaultParams]) -> FeverPlanSimilarResponse: ...
    @overload
    async def plans(self, **params: Unpack[FeverPlansStreamParams]) -> BinaryIO: ...
    @overload
    async def plans(self, **params: Unpack[FeverPlansTextResponseParams]) -> str: ...
    @overload
    async def plans(self, **params: Unpack[FeverPlansDefaultParams]) -> FeverPlansResponse: ...
    @overload
    async def top_cities(self, **params: Unpack[FeverTopCitiesStreamParams]) -> BinaryIO: ...
    @overload
    async def top_cities(self, **params: Unpack[FeverTopCitiesTextResponseParams]) -> str: ...
    @overload
    async def top_cities(self, **params: Unpack[FeverTopCitiesDefaultParams]) -> FeverTopCitiesResponse: ...

class _AsyncFeverGroup:
    @overload
    async def cities(self, **params: Unpack[FeverCitiesStreamParams]) -> BinaryIO: ...
    @overload
    async def cities(self, **params: Unpack[FeverCitiesTextResponseParams]) -> str: ...
    @overload
    async def cities(self, **params: Unpack[FeverCitiesDefaultParams]) -> FeverCitiesResponse: ...
    @overload
    async def feed(self, **params: Unpack[FeverFeedStreamParams]) -> BinaryIO: ...
    @overload
    async def feed(self, **params: Unpack[FeverFeedTextResponseParams]) -> str: ...
    @overload
    async def feed(self, **params: Unpack[FeverFeedDefaultParams]) -> FeverFeedResponse: ...
    @overload
    async def filters(self, **params: Unpack[FeverFiltersStreamParams]) -> BinaryIO: ...
    @overload
    async def filters(self, **params: Unpack[FeverFiltersTextResponseParams]) -> str: ...
    @overload
    async def filters(self, **params: Unpack[FeverFiltersDefaultParams]) -> FeverFiltersResponse: ...
    @overload
    async def plan(self, **params: Unpack[FeverPlanStreamParams]) -> BinaryIO: ...
    @overload
    async def plan(self, **params: Unpack[FeverPlanTextResponseParams]) -> str: ...
    @overload
    async def plan(self, **params: Unpack[FeverPlanDefaultParams]) -> FeverPlanResponse: ...
    @overload
    async def plan_places(self, **params: Unpack[FeverPlanPlacesStreamParams]) -> BinaryIO: ...
    @overload
    async def plan_places(self, **params: Unpack[FeverPlanPlacesTextResponseParams]) -> str: ...
    @overload
    async def plan_places(self, **params: Unpack[FeverPlanPlacesDefaultParams]) -> FeverPlanPlacesResponse: ...
    @overload
    async def plan_similar(self, **params: Unpack[FeverPlanSimilarStreamParams]) -> BinaryIO: ...
    @overload
    async def plan_similar(self, **params: Unpack[FeverPlanSimilarTextResponseParams]) -> str: ...
    @overload
    async def plan_similar(self, **params: Unpack[FeverPlanSimilarDefaultParams]) -> FeverPlanSimilarResponse: ...
    @overload
    async def plans(self, **params: Unpack[FeverPlansStreamParams]) -> BinaryIO: ...
    @overload
    async def plans(self, **params: Unpack[FeverPlansTextResponseParams]) -> str: ...
    @overload
    async def plans(self, **params: Unpack[FeverPlansDefaultParams]) -> FeverPlansResponse: ...
    @overload
    async def top_cities(self, **params: Unpack[FeverTopCitiesStreamParams]) -> BinaryIO: ...
    @overload
    async def top_cities(self, **params: Unpack[FeverTopCitiesTextResponseParams]) -> str: ...
    @overload
    async def top_cities(self, **params: Unpack[FeverTopCitiesDefaultParams]) -> FeverTopCitiesResponse: ...

FeverCitiesDefaultParams = TypedDict('FeverCitiesDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'query': Required[str],
    'locale': NotRequired[str],
}, total=False)

FeverCitiesTextResponseParams = TypedDict('FeverCitiesTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'query': Required[str],
    'locale': NotRequired[str],
}, total=False)

FeverCitiesStreamParams = TypedDict('FeverCitiesStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'query': Required[str],
    'locale': NotRequired[str],
}, total=False)

FeverFeedDefaultParams = TypedDict('FeverFeedDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'city_code': Required[str],
    'pill_id': NotRequired[str],
}, total=False)

FeverFeedTextResponseParams = TypedDict('FeverFeedTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'city_code': Required[str],
    'pill_id': NotRequired[str],
}, total=False)

FeverFeedStreamParams = TypedDict('FeverFeedStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'city_code': Required[str],
    'pill_id': NotRequired[str],
}, total=False)

FeverFiltersDefaultParams = TypedDict('FeverFiltersDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'city_code': Required[str],
}, total=False)

FeverFiltersTextResponseParams = TypedDict('FeverFiltersTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'city_code': Required[str],
}, total=False)

FeverFiltersStreamParams = TypedDict('FeverFiltersStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'city_code': Required[str],
}, total=False)

FeverPlanDefaultParams = TypedDict('FeverPlanDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'plan_id': Required[int],
}, total=False)

FeverPlanTextResponseParams = TypedDict('FeverPlanTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'plan_id': Required[int],
}, total=False)

FeverPlanStreamParams = TypedDict('FeverPlanStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'plan_id': Required[int],
}, total=False)

FeverPlanPlacesDefaultParams = TypedDict('FeverPlanPlacesDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'plan_id': Required[int],
}, total=False)

FeverPlanPlacesTextResponseParams = TypedDict('FeverPlanPlacesTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'plan_id': Required[int],
}, total=False)

FeverPlanPlacesStreamParams = TypedDict('FeverPlanPlacesStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'plan_id': Required[int],
}, total=False)

FeverPlanSimilarDefaultParams = TypedDict('FeverPlanSimilarDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'plan_id': Required[int],
    'city_code': Required[str],
}, total=False)

FeverPlanSimilarTextResponseParams = TypedDict('FeverPlanSimilarTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'plan_id': Required[int],
    'city_code': Required[str],
}, total=False)

FeverPlanSimilarStreamParams = TypedDict('FeverPlanSimilarStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'plan_id': Required[int],
    'city_code': Required[str],
}, total=False)

FeverPlansDefaultParams = TypedDict('FeverPlansDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'city_code': Required[str],
    'query': NotRequired[str],
    'locale': NotRequired[str],
    'latitude': NotRequired[float],
    'longitude': NotRequired[float],
    'page': NotRequired[int],
    'page_size': NotRequired[int],
    'whatplanfilter_id': NotRequired[str],
    'date_start': NotRequired[int],
    'date_end': NotRequired[int],
    'sort_type': NotRequired[Literal['popularity', 'price', 'rating', 'closest_session', 'distance', 'random', 'id']],
    'ne_lat': NotRequired[float],
    'ne_lng': NotRequired[float],
    'sw_lat': NotRequired[float],
    'sw_lng': NotRequired[float],
}, total=False)

FeverPlansTextResponseParams = TypedDict('FeverPlansTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'city_code': Required[str],
    'query': NotRequired[str],
    'locale': NotRequired[str],
    'latitude': NotRequired[float],
    'longitude': NotRequired[float],
    'page': NotRequired[int],
    'page_size': NotRequired[int],
    'whatplanfilter_id': NotRequired[str],
    'date_start': NotRequired[int],
    'date_end': NotRequired[int],
    'sort_type': NotRequired[Literal['popularity', 'price', 'rating', 'closest_session', 'distance', 'random', 'id']],
    'ne_lat': NotRequired[float],
    'ne_lng': NotRequired[float],
    'sw_lat': NotRequired[float],
    'sw_lng': NotRequired[float],
}, total=False)

FeverPlansStreamParams = TypedDict('FeverPlansStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'city_code': Required[str],
    'query': NotRequired[str],
    'locale': NotRequired[str],
    'latitude': NotRequired[float],
    'longitude': NotRequired[float],
    'page': NotRequired[int],
    'page_size': NotRequired[int],
    'whatplanfilter_id': NotRequired[str],
    'date_start': NotRequired[int],
    'date_end': NotRequired[int],
    'sort_type': NotRequired[Literal['popularity', 'price', 'rating', 'closest_session', 'distance', 'random', 'id']],
    'ne_lat': NotRequired[float],
    'ne_lng': NotRequired[float],
    'sw_lat': NotRequired[float],
    'sw_lng': NotRequired[float],
}, total=False)

FeverTopCitiesDefaultParams = TypedDict('FeverTopCitiesDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
}, total=False)

FeverTopCitiesTextResponseParams = TypedDict('FeverTopCitiesTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
}, total=False)

FeverTopCitiesStreamParams = TypedDict('FeverTopCitiesStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
}, total=False)
