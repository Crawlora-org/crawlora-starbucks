# Crawlora Starbucks Rust SDK Operations

Generated from `openapi/public.json`. Deprecated, admin, and internal operations are excluded from this SDK contract.

Total operations: `5`

| Group | SDK method | Operation ID | HTTP | Params | Auth | Response | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- |
| starbucks | `starbucks.menu` | `starbucks-menu` | `GET /starbucks/menu` | `store_number` (query String)<br>`market` (query String enum{us, ca}) | `ApiKeyAuth` | `StarbucksMenuResponse` |  |
| starbucks | `starbucks.nearest_store` | `starbucks-nearest-store` | `GET /starbucks/nearest-store` | `lat` (query f64 required)<br>`lng` (query f64 required)<br>`market` (query String enum{us, ca}) | `ApiKeyAuth` | `StarbucksNearestStoreResponse` |  |
| starbucks | `starbucks.product` | `starbucks-product` | `GET /starbucks/product/{product_number}/{form}` | `product_number` (path String required)<br>`form` (path String enum{hot, iced, single, packaged, whole-bean, via} required)<br>`store_number` (query String)<br>`market` (query String enum{us, ca}) | `ApiKeyAuth` | `StarbucksProductResponse` |  |
| starbucks | `starbucks.nutrition` | `starbucks-nutrition` | `POST /starbucks/product/{product_number}/{form}/nutrition` | `product_number` (path String required)<br>`form` (path String enum{hot} required)<br>`request` (body ModelStarbucksNutritionOption required) | `ApiKeyAuth` | `StarbucksNutritionResponse` |  |
| starbucks | `starbucks.stores` | `starbucks-stores` | `GET /starbucks/stores` | `place` (query String)<br>`lat` (query f64)<br>`lng` (query f64)<br>`market` (query String enum{us, ca}) | `ApiKeyAuth` | `StarbucksStoresResponse` |  |
