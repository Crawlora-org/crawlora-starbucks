# Starbucks API endpoint reference and client usage

This reference lists all 5 public Starbucks API endpoints exposed by the JavaScript/TypeScript, Python, Go, Ruby, Java, PHP, and Rust clients, including the `@crawlora-org/starbucks`, `crawlora-starbucks`, and `crawlora-starbucks` packages. The clients call Crawlora's hosted API. Set `CRAWLORA_API_KEY` to a key for your Crawlora account before making requests. Service usage is billed under that account. These clients do not run a browser or scrape Starbucks locally; Crawlora is independent from and not endorsed by Starbucks or its owners.

The package tracks the public API contract revision `sha256:d63dc97a46bbabd9a6b2bd34bff0ab946e032ac3dc022a4ec66593e5621b2dae` bundled with release `0.1.0`. Maintainers can preview daily contract updates with the repository's `Sync live API contract` workflow; unchanged contracts do not produce package releases.

All language packages expose the selected public API operations in the bundled contract. JavaScript uses camelCase methods, Python and Rust use snake_case methods. JavaScript, Python, and Rust methods are grouped under `starbucks`; Rust uses typed parameter structs and returns the complete HTTP response.

## Examples

The checked-in examples discover current entities or feeds before making the related requests, using parameter names and values supported by the API contract:

- [JavaScript](../examples/javascript.mjs)
- [Python](../examples/python.py)
- [Rust](../rust/examples/quick_start.rs)



## Complete operation reference

Required and optional parameter names below come from this package's generated OpenAPI contract. Path parameters are passed alongside query and body values in the same method argument object/keywords.

| JavaScript | Python | Rust | Endpoint | Parameters | Description |
| --- | --- | --- | --- | --- | --- |
| `menu` | `menu` | `starbucks.menu` | `GET /starbucks/menu` | `store_number` (query, optional), `market` (query, optional; values: `us`, `ca`) | Browse the full Starbucks menu |
| `nearestStore` | `nearest_store` | `starbucks.nearest_store` | `GET /starbucks/nearest-store` | `lat` (query, required), `lng` (query, required), `market` (query, optional; values: `us`, `ca`) | Locate the closest Starbucks to a coordinate |
| `nutrition` | `nutrition` | `starbucks.nutrition` | `POST /starbucks/product/{product_number}/{form}/nutrition` | `product_number` (path, required), `form` (path, required; values: `hot`), `request` (body, required) | Recalculate nutrition for a customized Starbucks drink |
| `product` | `product` | `starbucks.product` | `GET /starbucks/product/{product_number}/{form}` | `product_number` (path, required), `form` (path, required; values: `hot`, `iced`, `single`, `packaged`, `whole-bean`, `via`), `store_number` (query, optional), `market` (query, optional; values: `us`, `ca`) | Get one Starbucks product with nutrition |
| `stores` | `stores` | `starbucks.stores` | `GET /starbucks/stores` | `place` (query, optional), `lat` (query, optional), `lng` (query, optional), `market` (query, optional; values: `us`, `ca`) | Find nearby Starbucks stores worldwide |

## Client forms

- JavaScript: import `StarbucksClient` (also exported as `Client`) from `@crawlora-org/starbucks`; use `new StarbucksClient({ apiKey })` and `await client.method({ ... })`.
- Python: import `StarbucksClient` (also exported as `Client`) from `crawlora_starbucks`; use `with StarbucksClient(api_key=...) as client` and `client.method(...)`.
- Python async class: `AsyncStarbucksClient`, used with `async with` and `await`.
- Rust: add `crawlora-starbucks` with Cargo; import `Client` and the generated operation parameter struct, then call `client.starbucks.<snake_case_method>(params).await`. See the [Rust example](https://github.com/Crawlora-org/crawlora-starbucks/blob/main/rust/examples/quick_start.rs).

See the package READMEs for installation details. Keep API keys in environment variables or a secret store; do not commit them.
