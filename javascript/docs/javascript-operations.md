# Crawlora Starbucks JavaScript Client Operations

Generated from `openapi/public.json`. Deprecated, admin, and internal operations are excluded from this SDK contract.

Total operations: `5`

| Group | SDK method | Operation ID | HTTP | Params | Auth | Response | Notes |
| --- | --- | --- | --- | --- | --- | --- | --- |
| starbucks | `starbucks.menu` | `starbucks-menu` | `GET /starbucks/menu` | `store_number` (query string)<br>`market` (query "us" \| "ca") | `ApiKeyAuth` | `StarbucksMenuResponse` |  |
| starbucks | `starbucks.nearestStore` | `starbucks-nearest-store` | `GET /starbucks/nearest-store` | `lat` (query number required)<br>`lng` (query number required)<br>`market` (query "us" \| "ca") | `ApiKeyAuth` | `StarbucksNearestStoreResponse` |  |
| starbucks | `starbucks.product` | `starbucks-product` | `GET /starbucks/product/{product_number}/{form}` | `product_number` (path string required)<br>`form` (path "hot" \| "iced" \| "single" \| "packaged" \| "whole-bean" \| "via" required)<br>`store_number` (query string)<br>`market` (query "us" \| "ca") | `ApiKeyAuth` | `StarbucksProductResponse` |  |
| starbucks | `starbucks.nutrition` | `starbucks-nutrition` | `POST /starbucks/product/{product_number}/{form}/nutrition` | `product_number` (path string required)<br>`form` (path "hot" required)<br>`request` (body string required) | `ApiKeyAuth` | `StarbucksNutritionResponse` |  |
| starbucks | `starbucks.stores` | `starbucks-stores` | `GET /starbucks/stores` | `place` (query string)<br>`lat` (query number)<br>`lng` (query number)<br>`market` (query "us" \| "ca") | `ApiKeyAuth` | `StarbucksStoresResponse` |  |
