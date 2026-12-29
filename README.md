# Starbucks clients for Crawlora

Official Crawlora client packages for the hosted Starbucks API. Access 5 API endpoints covering store locations, national menus, product details, and nutrition from JavaScript/TypeScript, Python, Go, Ruby, Java, PHP, and Rust. These clients call Crawlora's hosted API; they do not scrape Starbucks locally. Requests use your Crawlora account and `CRAWLORA_API_KEY`; service usage follows your account billing plan. Crawlora is independent from and not affiliated with or endorsed by Starbucks or its owners.

[Try in Playground](https://crawlora.net/playground?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=starbucks-repository-playground) · [Sign up](https://crawlora.net/signup?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=starbucks-repository-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=starbucks-repository-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=starbucks-repository-pricing)

## Language packages

- JavaScript / TypeScript: [`@crawlora-org/starbucks`](javascript/README.md)
- Python: [`crawlora-starbucks`](python/README.md)
- Go: [`github.com/Crawlora-org/crawlora-starbucks`](go.mod)
- Ruby: [`crawlora-starbucks`](ruby/README.md)
- Java: [`net.crawlora:crawlora-starbucks:0.1.0`](java/README.md)
- PHP: [`crawlora/starbucks`](php/README.md)
- Rust: [`crawlora-starbucks`](rust/README.md)

For installation and runnable examples, use the README for your language. See the [API endpoint and parameter reference](docs/usage.md) for shared operation details.

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=starbucks-repository-signup), open the [Crawlora console](https://crawlora.net/app?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=starbucks-repository-console) to get an API key, or read the [API documentation](https://crawlora.net/docs?utm_source=github&utm_medium=referral&utm_campaign=platform-clients&utm_content=starbucks-repository-api-docs). Keep `CRAWLORA_API_KEY` out of source control.

## API coverage and supported endpoints

The seven language clients provide access to all 5 selected public Starbucks API operations. Search or browse by endpoint path and operation ID below; the [complete API reference](docs/usage.md) adds parameters, enums, and response details.

| Method | Endpoint | API operation | Description |
| --- | --- | --- | --- |
| `GET` | `/starbucks/menu` | `starbucks-menu` | Browse the full Starbucks menu |
| `GET` | `/starbucks/nearest-store` | `starbucks-nearest-store` | Locate the closest Starbucks to a coordinate |
| `GET` | `/starbucks/product/{product_number}/{form}` | `starbucks-product` | Get one Starbucks product with nutrition |
| `POST` | `/starbucks/product/{product_number}/{form}/nutrition` | `starbucks-nutrition` | Recalculate nutrition for a customized Starbucks drink |
| `GET` | `/starbucks/stores` | `starbucks-stores` | Find nearby Starbucks stores worldwide |

## License

MIT. See [LICENSE](LICENSE).
