# Crawlora Starbucks API client for PHP (`crawlora/starbucks`)

This PHP package calls Crawlora's hosted Starbucks API at `https://api.crawlora.net/api/v1`. It exposes 5 endpoints covering store locations, national menus, product details, and nutrition. It does not call or scrape Starbucks directly. Requests require a Crawlora API key and use your Crawlora account's service plan.

[Try in Playground](https://crawlora.net/playground?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=starbucks-php-playground) · [Sign up](https://crawlora.net/signup?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=starbucks-php-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=starbucks-php-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=starbucks-php-pricing)

## Install

```sh
composer require crawlora/starbucks
```

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=starbucks-php-signup), open the [Crawlora console](https://crawlora.net/app?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=starbucks-php-console) to get an API key, then set `CRAWLORA_API_KEY` in your environment.

```php
<?php
require __DIR__ . '/vendor/autoload.php';

$client = new Crawlora\Starbucks\Client(apiKey: getenv('CRAWLORA_API_KEY'));
$result = $client->request("starbucks-menu", []);
print_r($result);
$client->close();
```

The client uses PHP cURL and JSON. Constructor options are `apiKey`, `baseUrl`, and `timeout`. Call the operation-specific method for direct access to each supported operation, or `request($operationId, $params, $responseType)` to dispatch by operation ID. Set `$responseType` to `text` for raw text output such as transcript formats. The package includes 5 API operations.

## Supported Starbucks API endpoints

Browse every route included in this Composer package. The [endpoint reference](https://github.com/Crawlora-org/crawlora-starbucks/blob/main/docs/usage.md) includes parameter and response details.

| Method | Endpoint | API operation | Description |
| --- | --- | --- | --- |
| `GET` | `/starbucks/menu` | `starbucks-menu` | Browse the full Starbucks menu |
| `GET` | `/starbucks/nearest-store` | `starbucks-nearest-store` | Locate the closest Starbucks to a coordinate |
| `GET` | `/starbucks/product/{product_number}/{form}` | `starbucks-product` | Get one Starbucks product with nutrition |
| `POST` | `/starbucks/product/{product_number}/{form}/nutrition` | `starbucks-nutrition` | Recalculate nutrition for a customized Starbucks drink |
| `GET` | `/starbucks/stores` | `starbucks-stores` | Find nearby Starbucks stores worldwide |

See [Crawlora](https://crawlora.net/?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=starbucks-php-homepage), the [API documentation](https://crawlora.net/docs?utm_source=packagist&utm_medium=referral&utm_campaign=platform-clients&utm_content=starbucks-php-api-docs), and the [PHP client source](https://github.com/Crawlora-org/crawlora-starbucks). The complete operation and parameter reference is in the [platform repository](https://github.com/Crawlora-org/crawlora-starbucks/blob/main/docs/usage.md).
