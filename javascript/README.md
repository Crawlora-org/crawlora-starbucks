# @crawlora-org/starbucks — Starbucks API client for JavaScript and TypeScript

JavaScript and TypeScript client for Crawlora's hosted Starbucks API.
It exposes 5 API endpoints for store locations, national menus, product details, and nutrition through [Crawlora](https://crawlora.net/?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=starbucks-javascript-homepage). It does not run a browser or scrape Starbucks locally. A Crawlora account and `CRAWLORA_API_KEY` are required, and API use is billed under your Crawlora account. Crawlora is independent from and not endorsed by Starbucks or its owners.

[Try in Playground](https://crawlora.net/playground?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=starbucks-javascript-playground) · [Sign up](https://crawlora.net/signup?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=starbucks-javascript-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=starbucks-javascript-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=starbucks-javascript-pricing)

## Install

```sh
npm install @crawlora-org/starbucks
```

## Get an API key

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=starbucks-javascript-signup), then open the [Crawlora console](https://crawlora.net/app?utm_source=npm&utm_medium=referral&utm_campaign=platform-clients&utm_content=starbucks-javascript-console) for API-key setup. Set your key in the shell before running the client:

```sh
export CRAWLORA_API_KEY="your-crawlora-api-key"
```

## Use

Save this example as `example.mjs`, then run `node example.mjs` after installing the package and setting your API key.

```js
import process from "node:process";
import { StarbucksClient } from "@crawlora-org/starbucks";

const apiKey = process.env.CRAWLORA_API_KEY;
if (!apiKey) throw new Error("Set CRAWLORA_API_KEY before running this example.");
const client = new StarbucksClient({ apiKey });
const result1 = await client.menu({});
console.log(result1);
const result2 = await client.stores({ place: "Seattle, WA" });
console.log(result2);
```

The client also exports `Client` as an alias for `StarbucksClient`. Operation
methods are available directly in camelCase and through the `starbucks`
group. See the full method and parameter list in the [online reference](https://github.com/Crawlora-org/crawlora-starbucks/blob/main/docs/usage.md).

Methods return promises and can be awaited. See the [runnable example](https://github.com/Crawlora-org/crawlora-starbucks/blob/main/examples/javascript.mjs) for a complete usage example.

## Supported Starbucks API endpoints

This package exposes each route below as a direct method and through the `starbucks` group. See the [endpoint and parameter reference](https://github.com/Crawlora-org/crawlora-starbucks/blob/main/docs/usage.md) for complete input details.

| Method | Endpoint | API operation | Description |
| --- | --- | --- | --- |
| `GET` | `/starbucks/menu` | `starbucks-menu` | Browse the full Starbucks menu |
| `GET` | `/starbucks/nearest-store` | `starbucks-nearest-store` | Locate the closest Starbucks to a coordinate |
| `GET` | `/starbucks/product/{product_number}/{form}` | `starbucks-product` | Get one Starbucks product with nutrition |
| `POST` | `/starbucks/product/{product_number}/{form}/nutrition` | `starbucks-nutrition` | Recalculate nutrition for a customized Starbucks drink |
| `GET` | `/starbucks/stores` | `starbucks-stores` | Find nearby Starbucks stores worldwide |

## Configuration

Pass your key through `apiKey` or set `CRAWLORA_API_KEY` and read it from the
environment. Keep credentials out of source control and logs. Requests are
made to Crawlora's hosted API. Response data and availability depend on
Crawlora's current API behavior.
