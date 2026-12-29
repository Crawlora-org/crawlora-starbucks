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
    'error_code': NotRequired[str],
    'msg': NotRequired[Any],
    'retryable': NotRequired[bool],
}, total=False)

ModelStarbucksStoresResponseDoc = TypedDict('ModelStarbucksStoresResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelStarbucksStoreResponse],
    'msg': NotRequired[str],
}, total=False)

ModelStarbucksStoreResponse = TypedDict('ModelStarbucksStoreResponse', {
    'count': NotRequired[int],
    'fetched_at': NotRequired[str],
    'lat': NotRequired[float],
    'lng': NotRequired[float],
    'market': NotRequired[str],
    'place': NotRequired[str],
    'place_not_found': NotRequired[bool],
    'result_capped': NotRequired[bool],
    'source_url': NotRequired[str],
    'stores': NotRequired[list[ModelStarbucksStore]],
}, total=False)

ModelStarbucksStore = TypedDict('ModelStarbucksStore', {
    'address': NotRequired[str],
    'amenities': NotRequired[list[ModelStarbucksAmenity]],
    'city': NotRequired[str],
    'country': NotRequired[str],
    'distance_miles': NotRequired[float],
    'extras': NotRequired[dict[str, Any]],
    'guest_ordering': NotRequired[bool],
    'hours_status': NotRequired[str],
    'id': NotRequired[str],
    'is_open_24_hours': NotRequired[bool],
    'latitude': NotRequired[float],
    'longitude': NotRequired[float],
    'mobile_ordering_availability': NotRequired[str],
    'name': NotRequired[str],
    'open': NotRequired[bool],
    'open_status': NotRequired[str],
    'ownership_type_code': NotRequired[str],
    'phone': NotRequired[str],
    'pick_up_options': NotRequired[list[ModelStarbucksPickUpOption]],
    'postal_code': NotRequired[str],
    'schedule': NotRequired[list[ModelStarbucksStoreDay]],
    'state': NotRequired[str],
    'store_number': NotRequired[str],
    'time_zone': NotRequired[str],
}, total=False)

ModelStarbucksStoreDay = TypedDict('ModelStarbucksStoreDay', {
    'day_of_week': NotRequired[str],
    'holiday': NotRequired[str],
    'hours': NotRequired[str],
    'open': NotRequired[bool],
}, total=False)

ModelStarbucksPickUpOption = TypedDict('ModelStarbucksPickUpOption', {
    'available': NotRequired[bool],
    'code': NotRequired[str],
    'name': NotRequired[str],
}, total=False)

ModelStarbucksAmenity = TypedDict('ModelStarbucksAmenity', {
    'code': NotRequired[str],
    'name': NotRequired[str],
}, total=False)

ModelStarbucksNutritionResponseDoc = TypedDict('ModelStarbucksNutritionResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelStarbucksNutritionResponse],
    'msg': NotRequired[str],
}, total=False)

ModelStarbucksNutritionResponse = TypedDict('ModelStarbucksNutritionResponse', {
    'extras': NotRequired[dict[str, Any]],
    'fetched_at': NotRequired[str],
    'form': NotRequired[str],
    'ignored_modifiers': NotRequired[list[ModelStarbucksNutritionModifier]],
    'market': NotRequired[str],
    'modifiers': NotRequired[list[ModelStarbucksNutritionModifier]],
    'product_number': NotRequired[str],
    'size_sku': NotRequired[str],
    'source_url': NotRequired[str],
    'values': NotRequired[list[ModelStarbucksNutritionValue]],
}, total=False)

ModelStarbucksNutritionValue = TypedDict('ModelStarbucksNutritionValue', {
    'key': NotRequired[str],
    'name': NotRequired[str],
    'unit_of_measure': NotRequired[str],
    'value': NotRequired[str],
}, total=False)

ModelStarbucksNutritionModifier = TypedDict('ModelStarbucksNutritionModifier', {
    'quantity': NotRequired[int],
    'replaced_sku': NotRequired[str],
    'sku': NotRequired[str],
}, total=False)

ModelStarbucksNutritionOption = TypedDict('ModelStarbucksNutritionOption', {
    'form': NotRequired[str],
    'market': NotRequired[str],
    'modifiers': Required[list[ModelStarbucksNutritionModifier]],
    'product_number': NotRequired[str],
    'size_sku': Required[str],
}, total=False)

ModelStarbucksProductResponseDoc = TypedDict('ModelStarbucksProductResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelStarbucksProductResponse],
    'msg': NotRequired[str],
}, total=False)

ModelStarbucksProductResponse = TypedDict('ModelStarbucksProductResponse', {
    'description': NotRequired[str],
    'extras': NotRequired[dict[str, Any]],
    'fetched_at': NotRequired[str],
    'form': NotRequired[str],
    'image_url': NotRequired[str],
    'in_catalog': NotRequired[bool],
    'market': NotRequired[str],
    'name': NotRequired[str],
    'options': NotRequired[list[ModelStarbucksProductOptionGroup]],
    'product_number': NotRequired[str],
    'product_type': NotRequired[str],
    'sizes': NotRequired[list[ModelStarbucksProductSize]],
    'source_url': NotRequired[str],
    'star_cost': NotRequired[int],
    'store_number': NotRequired[str],
}, total=False)

ModelStarbucksProductSize = TypedDict('ModelStarbucksProductSize', {
    'default_recipe': NotRequired[list[ModelStarbucksRecipeModifier]],
    'display_name': NotRequired[str],
    'nutrition': NotRequired[ModelStarbucksNutrition],
    'size_code': NotRequired[str],
    'sku': NotRequired[str],
}, total=False)

ModelStarbucksNutrition = TypedDict('ModelStarbucksNutrition', {
    'calories': NotRequired[str],
    'calories_from_fat': NotRequired[str],
    'facts': NotRequired[list[ModelStarbucksNutritionFact]],
    'serving_size': NotRequired[str],
}, total=False)

ModelStarbucksNutritionFact = TypedDict('ModelStarbucksNutritionFact', {
    'daily_percent_value': NotRequired[str],
    'name': NotRequired[str],
    'subfacts': NotRequired[list[ModelStarbucksNutritionFact]],
    'unit_of_measure': NotRequired[str],
    'value': NotRequired[str],
}, total=False)

ModelStarbucksRecipeModifier = TypedDict('ModelStarbucksRecipeModifier', {
    'form_code': NotRequired[str],
    'name': NotRequired[str],
    'option_product_number': NotRequired[str],
    'preparation_only': NotRequired[bool],
    'quantity': NotRequired[int],
    'sku': NotRequired[str],
}, total=False)

ModelStarbucksProductOptionGroup = TypedDict('ModelStarbucksProductOptionGroup', {
    'name': NotRequired[str],
    'type': NotRequired[str],
}, total=False)

ModelStarbucksNearestStoreResponseDoc = TypedDict('ModelStarbucksNearestStoreResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelStarbucksNearestStoreResponse],
    'msg': NotRequired[str],
}, total=False)

ModelStarbucksNearestStoreResponse = TypedDict('ModelStarbucksNearestStoreResponse', {
    'distance_miles': NotRequired[float],
    'extras': NotRequired[dict[str, Any]],
    'fetched_at': NotRequired[str],
    'found': NotRequired[bool],
    'lat': NotRequired[float],
    'lng': NotRequired[float],
    'market': NotRequired[str],
    'nearest_latitude': NotRequired[float],
    'nearest_longitude': NotRequired[float],
    'source_url': NotRequired[str],
}, total=False)

ModelStarbucksMenuResponseDoc = TypedDict('ModelStarbucksMenuResponseDoc', {
    'code': NotRequired[int],
    'data': NotRequired[ModelStarbucksMenuResponse],
    'msg': NotRequired[str],
}, total=False)

ModelStarbucksMenuResponse = TypedDict('ModelStarbucksMenuResponse', {
    'categories': NotRequired[list[ModelStarbucksMenuCategory]],
    'category_count': NotRequired[int],
    'extras': NotRequired[dict[str, Any]],
    'fetched_at': NotRequired[str],
    'market': NotRequired[str],
    'product_count': NotRequired[int],
    'source_url': NotRequired[str],
    'store_number': NotRequired[str],
}, total=False)

ModelStarbucksMenuCategory = TypedDict('ModelStarbucksMenuCategory', {
    'children': NotRequired[list[ModelStarbucksMenuCategory]],
    'display_order': NotRequired[int],
    'hero_image_url': NotRequired[str],
    'image_url': NotRequired[str],
    'name': NotRequired[str],
    'products': NotRequired[list[ModelStarbucksMenuProduct]],
}, total=False)

ModelStarbucksMenuProduct = TypedDict('ModelStarbucksMenuProduct', {
    'availability': NotRequired[str],
    'default_size': NotRequired[str],
    'default_size_sku': NotRequired[str],
    'display_order': NotRequired[int],
    'form': NotRequired[str],
    'image_url': NotRequired[str],
    'menu_uri': NotRequired[str],
    'name': NotRequired[str],
    'product_detail_url': NotRequired[str],
    'product_number': NotRequired[str],
    'product_type': NotRequired[str],
    'sizes': NotRequired[list[str]],
}, total=False)

StarbucksMenuResponse = ModelStarbucksMenuResponseDoc
StarbucksMenuParams = TypedDict('StarbucksMenuParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'store_number': NotRequired[str],
    'market': NotRequired[Literal['us', 'ca']],
}, total=False)

StarbucksNearestStoreResponse = ModelStarbucksNearestStoreResponseDoc
StarbucksNearestStoreParams = TypedDict('StarbucksNearestStoreParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'lat': Required[float],
    'lng': Required[float],
    'market': NotRequired[Literal['us', 'ca']],
}, total=False)

StarbucksProductResponse = ModelStarbucksProductResponseDoc
StarbucksProductParams = TypedDict('StarbucksProductParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'product_number': Required[str],
    'form': Required[Literal['hot', 'iced', 'single', 'packaged', 'whole-bean', 'via']],
    'store_number': NotRequired[str],
    'market': NotRequired[Literal['us', 'ca']],
}, total=False)

StarbucksNutritionBody = ModelStarbucksNutritionOption
StarbucksNutritionResponse = ModelStarbucksNutritionResponseDoc
StarbucksNutritionParams = TypedDict('StarbucksNutritionParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'product_number': Required[str],
    'form': Required[Literal['hot']],
    'request': Required[StarbucksNutritionBody],
}, total=False)

StarbucksStoresResponse = ModelStarbucksStoresResponseDoc
StarbucksStoresParams = TypedDict('StarbucksStoresParams', {
    '_response_type': NotRequired[ResponseType],
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    'place': NotRequired[str],
    'lat': NotRequired[float],
    'lng': NotRequired[float],
    'market': NotRequired[Literal['us', 'ca']],
}, total=False)

class StarbucksGroup:
    @overload
    def menu(self, **params: Unpack[StarbucksMenuStreamParams]) -> BinaryIO: ...
    @overload
    def menu(self, **params: Unpack[StarbucksMenuTextResponseParams]) -> str: ...
    @overload
    def menu(self, **params: Unpack[StarbucksMenuDefaultParams]) -> StarbucksMenuResponse: ...
    @overload
    def nearest_store(self, **params: Unpack[StarbucksNearestStoreStreamParams]) -> BinaryIO: ...
    @overload
    def nearest_store(self, **params: Unpack[StarbucksNearestStoreTextResponseParams]) -> str: ...
    @overload
    def nearest_store(self, **params: Unpack[StarbucksNearestStoreDefaultParams]) -> StarbucksNearestStoreResponse: ...
    @overload
    def product(self, **params: Unpack[StarbucksProductStreamParams]) -> BinaryIO: ...
    @overload
    def product(self, **params: Unpack[StarbucksProductTextResponseParams]) -> str: ...
    @overload
    def product(self, **params: Unpack[StarbucksProductDefaultParams]) -> StarbucksProductResponse: ...
    @overload
    def nutrition(self, **params: Unpack[StarbucksNutritionStreamParams]) -> BinaryIO: ...
    @overload
    def nutrition(self, **params: Unpack[StarbucksNutritionTextResponseParams]) -> str: ...
    @overload
    def nutrition(self, **params: Unpack[StarbucksNutritionDefaultParams]) -> StarbucksNutritionResponse: ...
    @overload
    def stores(self, **params: Unpack[StarbucksStoresStreamParams]) -> BinaryIO: ...
    @overload
    def stores(self, **params: Unpack[StarbucksStoresTextResponseParams]) -> str: ...
    @overload
    def stores(self, **params: Unpack[StarbucksStoresDefaultParams]) -> StarbucksStoresResponse: ...

OperationId = Literal[
    'starbucks-menu',
    'starbucks-nearest-store',
    'starbucks-product',
    'starbucks-nutrition',
    'starbucks-stores',
]

class CrawloraClient:
    starbucks: StarbucksGroup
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
        operation_id: Literal['starbucks-menu'],
        params: StarbucksMenuParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> StarbucksMenuResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['starbucks-nearest-store'],
        params: StarbucksNearestStoreParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> StarbucksNearestStoreResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['starbucks-product'],
        params: StarbucksProductParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> StarbucksProductResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['starbucks-nutrition'],
        params: StarbucksNutritionParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> StarbucksNutritionResponse: ...
    @overload
    def operation(
        self,
        operation_id: Literal['starbucks-stores'],
        params: StarbucksStoresParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> StarbucksStoresResponse: ...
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
        operation_id: Literal['starbucks-menu'],
        params: StarbucksMenuParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> StarbucksMenuResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['starbucks-nearest-store'],
        params: StarbucksNearestStoreParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> StarbucksNearestStoreResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['starbucks-product'],
        params: StarbucksProductParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> StarbucksProductResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['starbucks-nutrition'],
        params: StarbucksNutritionParams,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> StarbucksNutritionResponse: ...
    @overload
    def request(
        self,
        operation_id: Literal['starbucks-stores'],
        params: StarbucksStoresParams = ...,
        *,
        response_type: ResponseType = ...,
        timeout: float | None = ...,
        headers: Mapping[str, str] | None = ...,
        retries: int | None = ...,
        retry_predicate: Callable[[int, BaseException | None], bool] | None = ...,
    ) -> StarbucksStoresResponse: ...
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

class StarbucksClient(CrawloraClient):
    def __enter__(self) -> StarbucksClient: ...
    @overload
    def menu(self, **params: Unpack[StarbucksMenuStreamParams]) -> BinaryIO: ...
    @overload
    def menu(self, **params: Unpack[StarbucksMenuTextResponseParams]) -> str: ...
    @overload
    def menu(self, **params: Unpack[StarbucksMenuDefaultParams]) -> StarbucksMenuResponse: ...
    @overload
    def nearest_store(self, **params: Unpack[StarbucksNearestStoreStreamParams]) -> BinaryIO: ...
    @overload
    def nearest_store(self, **params: Unpack[StarbucksNearestStoreTextResponseParams]) -> str: ...
    @overload
    def nearest_store(self, **params: Unpack[StarbucksNearestStoreDefaultParams]) -> StarbucksNearestStoreResponse: ...
    @overload
    def product(self, **params: Unpack[StarbucksProductStreamParams]) -> BinaryIO: ...
    @overload
    def product(self, **params: Unpack[StarbucksProductTextResponseParams]) -> str: ...
    @overload
    def product(self, **params: Unpack[StarbucksProductDefaultParams]) -> StarbucksProductResponse: ...
    @overload
    def nutrition(self, **params: Unpack[StarbucksNutritionStreamParams]) -> BinaryIO: ...
    @overload
    def nutrition(self, **params: Unpack[StarbucksNutritionTextResponseParams]) -> str: ...
    @overload
    def nutrition(self, **params: Unpack[StarbucksNutritionDefaultParams]) -> StarbucksNutritionResponse: ...
    @overload
    def stores(self, **params: Unpack[StarbucksStoresStreamParams]) -> BinaryIO: ...
    @overload
    def stores(self, **params: Unpack[StarbucksStoresTextResponseParams]) -> str: ...
    @overload
    def stores(self, **params: Unpack[StarbucksStoresDefaultParams]) -> StarbucksStoresResponse: ...

class AsyncStarbucksClient(AsyncCrawloraClient):
    async def __aenter__(self) -> AsyncStarbucksClient: ...
    starbucks: _AsyncStarbucksGroup
    @overload
    async def menu(self, **params: Unpack[StarbucksMenuStreamParams]) -> BinaryIO: ...
    @overload
    async def menu(self, **params: Unpack[StarbucksMenuTextResponseParams]) -> str: ...
    @overload
    async def menu(self, **params: Unpack[StarbucksMenuDefaultParams]) -> StarbucksMenuResponse: ...
    @overload
    async def nearest_store(self, **params: Unpack[StarbucksNearestStoreStreamParams]) -> BinaryIO: ...
    @overload
    async def nearest_store(self, **params: Unpack[StarbucksNearestStoreTextResponseParams]) -> str: ...
    @overload
    async def nearest_store(self, **params: Unpack[StarbucksNearestStoreDefaultParams]) -> StarbucksNearestStoreResponse: ...
    @overload
    async def product(self, **params: Unpack[StarbucksProductStreamParams]) -> BinaryIO: ...
    @overload
    async def product(self, **params: Unpack[StarbucksProductTextResponseParams]) -> str: ...
    @overload
    async def product(self, **params: Unpack[StarbucksProductDefaultParams]) -> StarbucksProductResponse: ...
    @overload
    async def nutrition(self, **params: Unpack[StarbucksNutritionStreamParams]) -> BinaryIO: ...
    @overload
    async def nutrition(self, **params: Unpack[StarbucksNutritionTextResponseParams]) -> str: ...
    @overload
    async def nutrition(self, **params: Unpack[StarbucksNutritionDefaultParams]) -> StarbucksNutritionResponse: ...
    @overload
    async def stores(self, **params: Unpack[StarbucksStoresStreamParams]) -> BinaryIO: ...
    @overload
    async def stores(self, **params: Unpack[StarbucksStoresTextResponseParams]) -> str: ...
    @overload
    async def stores(self, **params: Unpack[StarbucksStoresDefaultParams]) -> StarbucksStoresResponse: ...

class _AsyncStarbucksGroup:
    @overload
    async def menu(self, **params: Unpack[StarbucksMenuStreamParams]) -> BinaryIO: ...
    @overload
    async def menu(self, **params: Unpack[StarbucksMenuTextResponseParams]) -> str: ...
    @overload
    async def menu(self, **params: Unpack[StarbucksMenuDefaultParams]) -> StarbucksMenuResponse: ...
    @overload
    async def nearest_store(self, **params: Unpack[StarbucksNearestStoreStreamParams]) -> BinaryIO: ...
    @overload
    async def nearest_store(self, **params: Unpack[StarbucksNearestStoreTextResponseParams]) -> str: ...
    @overload
    async def nearest_store(self, **params: Unpack[StarbucksNearestStoreDefaultParams]) -> StarbucksNearestStoreResponse: ...
    @overload
    async def product(self, **params: Unpack[StarbucksProductStreamParams]) -> BinaryIO: ...
    @overload
    async def product(self, **params: Unpack[StarbucksProductTextResponseParams]) -> str: ...
    @overload
    async def product(self, **params: Unpack[StarbucksProductDefaultParams]) -> StarbucksProductResponse: ...
    @overload
    async def nutrition(self, **params: Unpack[StarbucksNutritionStreamParams]) -> BinaryIO: ...
    @overload
    async def nutrition(self, **params: Unpack[StarbucksNutritionTextResponseParams]) -> str: ...
    @overload
    async def nutrition(self, **params: Unpack[StarbucksNutritionDefaultParams]) -> StarbucksNutritionResponse: ...
    @overload
    async def stores(self, **params: Unpack[StarbucksStoresStreamParams]) -> BinaryIO: ...
    @overload
    async def stores(self, **params: Unpack[StarbucksStoresTextResponseParams]) -> str: ...
    @overload
    async def stores(self, **params: Unpack[StarbucksStoresDefaultParams]) -> StarbucksStoresResponse: ...

StarbucksMenuDefaultParams = TypedDict('StarbucksMenuDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'store_number': NotRequired[str],
    'market': NotRequired[Literal['us', 'ca']],
}, total=False)

StarbucksMenuTextResponseParams = TypedDict('StarbucksMenuTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'store_number': NotRequired[str],
    'market': NotRequired[Literal['us', 'ca']],
}, total=False)

StarbucksMenuStreamParams = TypedDict('StarbucksMenuStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'store_number': NotRequired[str],
    'market': NotRequired[Literal['us', 'ca']],
}, total=False)

StarbucksNearestStoreDefaultParams = TypedDict('StarbucksNearestStoreDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'lat': Required[float],
    'lng': Required[float],
    'market': NotRequired[Literal['us', 'ca']],
}, total=False)

StarbucksNearestStoreTextResponseParams = TypedDict('StarbucksNearestStoreTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'lat': Required[float],
    'lng': Required[float],
    'market': NotRequired[Literal['us', 'ca']],
}, total=False)

StarbucksNearestStoreStreamParams = TypedDict('StarbucksNearestStoreStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'lat': Required[float],
    'lng': Required[float],
    'market': NotRequired[Literal['us', 'ca']],
}, total=False)

StarbucksProductDefaultParams = TypedDict('StarbucksProductDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'product_number': Required[str],
    'form': Required[Literal['hot', 'iced', 'single', 'packaged', 'whole-bean', 'via']],
    'store_number': NotRequired[str],
    'market': NotRequired[Literal['us', 'ca']],
}, total=False)

StarbucksProductTextResponseParams = TypedDict('StarbucksProductTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'product_number': Required[str],
    'form': Required[Literal['hot', 'iced', 'single', 'packaged', 'whole-bean', 'via']],
    'store_number': NotRequired[str],
    'market': NotRequired[Literal['us', 'ca']],
}, total=False)

StarbucksProductStreamParams = TypedDict('StarbucksProductStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'product_number': Required[str],
    'form': Required[Literal['hot', 'iced', 'single', 'packaged', 'whole-bean', 'via']],
    'store_number': NotRequired[str],
    'market': NotRequired[Literal['us', 'ca']],
}, total=False)

StarbucksNutritionDefaultParams = TypedDict('StarbucksNutritionDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'product_number': Required[str],
    'form': Required[Literal['hot']],
    'request': Required[StarbucksNutritionBody],
}, total=False)

StarbucksNutritionTextResponseParams = TypedDict('StarbucksNutritionTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'product_number': Required[str],
    'form': Required[Literal['hot']],
    'request': Required[StarbucksNutritionBody],
}, total=False)

StarbucksNutritionStreamParams = TypedDict('StarbucksNutritionStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'product_number': Required[str],
    'form': Required[Literal['hot']],
    'request': Required[StarbucksNutritionBody],
}, total=False)

StarbucksStoresDefaultParams = TypedDict('StarbucksStoresDefaultParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': NotRequired[Literal["auto", "json"]],
    'place': NotRequired[str],
    'lat': NotRequired[float],
    'lng': NotRequired[float],
    'market': NotRequired[Literal['us', 'ca']],
}, total=False)

StarbucksStoresTextResponseParams = TypedDict('StarbucksStoresTextResponseParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["text"]],
    'place': NotRequired[str],
    'lat': NotRequired[float],
    'lng': NotRequired[float],
    'market': NotRequired[Literal['us', 'ca']],
}, total=False)

StarbucksStoresStreamParams = TypedDict('StarbucksStoresStreamParams', {
    '_timeout': NotRequired[float],
    '_headers': NotRequired[Mapping[str, str]],
    '_response_type': Required[Literal["stream"]],
    'place': NotRequired[str],
    'lat': NotRequired[float],
    'lng': NotRequired[float],
    'market': NotRequired[Literal['us', 'ca']],
}, total=False)
