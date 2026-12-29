# Crawlora Starbucks API client for Ruby (`crawlora-starbucks`)

This Ruby gem calls Crawlora's hosted Starbucks API at `https://api.crawlora.net/api/v1`. It exposes 5 endpoints covering store locations, national menus, product details, and nutrition; it does not call or scrape Starbucks directly. Requests require your Crawlora API key and use your account's service plan.

[Try in Playground](https://crawlora.net/playground?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=starbucks-ruby-playground) · [Sign up](https://crawlora.net/signup?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=starbucks-ruby-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=starbucks-ruby-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=starbucks-ruby-pricing)

## Install

```ruby
gem "crawlora-starbucks"
```

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=starbucks-ruby-signup), open the [Crawlora console](https://crawlora.net/app?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=starbucks-ruby-console) to get an API key, and set `CRAWLORA_API_KEY` before running the client:

```ruby
require "json"
require "crawlora/starbucks"

client = Crawlora::Starbucks::Client.new
result = client.request("starbucks-menu", JSON.parse("{}"))
puts result
client.close
```

Use an operation-specific method for normal calls. `request(operation_id, params = {}, response_type: :auto)` is available for every operation. `response_type: :text` returns raw response text. This gem includes 5 API operations.

```ruby
client = Crawlora::Starbucks::Client.new(api_key: ENV.fetch("CRAWLORA_API_KEY"), timeout: 30)
# client.<operation_method>(<endpoint parameters>)
client.close
```

Client options include `api_key`, `base_url`, and `timeout`. Ruby stdlib provides the HTTP and JSON support.

## Supported Starbucks API endpoints

Browse every route included in this gem. The [endpoint reference](https://github.com/Crawlora-org/crawlora-starbucks/blob/main/docs/usage.md) includes parameter and response details.

| Method | Endpoint | API operation | Description |
| --- | --- | --- | --- |
| `GET` | `/starbucks/menu` | `starbucks-menu` | Browse the full Starbucks menu |
| `GET` | `/starbucks/nearest-store` | `starbucks-nearest-store` | Locate the closest Starbucks to a coordinate |
| `GET` | `/starbucks/product/{product_number}/{form}` | `starbucks-product` | Get one Starbucks product with nutrition |
| `POST` | `/starbucks/product/{product_number}/{form}/nutrition` | `starbucks-nutrition` | Recalculate nutrition for a customized Starbucks drink |
| `GET` | `/starbucks/stores` | `starbucks-stores` | Find nearby Starbucks stores worldwide |

See [Crawlora](https://crawlora.net/?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=starbucks-ruby-homepage), the [API documentation](https://crawlora.net/docs?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=starbucks-ruby-api-docs), and [the package repository](https://github.com/Crawlora-org/crawlora-starbucks) for account setup, the API operation reference, and release history.
