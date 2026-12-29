import { groups } from "./operations.js";
import {
  CrawloraClient,
  CrawloraClientError,
  CrawloraError,
  CrawloraNetworkError,
  CrawloraServerError
} from "./client.js";

export class StarbucksClient extends CrawloraClient {
  constructor(options = {}) {
    super({ ...options, userAgent: options.userAgent ?? "crawlora-starbucks-js/0.1.0" });
    this["menu"] = (...args) => this.request("starbucks-menu", ...args);
    this["nearestStore"] = (...args) => this.request("starbucks-nearest-store", ...args);
    this["product"] = (...args) => this.request("starbucks-product", ...args);
    this["nutrition"] = (...args) => this.request("starbucks-nutrition", ...args);
    this["stores"] = (...args) => this.request("starbucks-stores", ...args);
  }
}

export { StarbucksClient as Client };
export {
  CrawloraClient,
  CrawloraClientError,
  CrawloraError,
  CrawloraNetworkError,
  CrawloraServerError
};
export { groups, operations, operationCount, OperationIds } from "./operations.js";
export const VERSION = "0.1.0";
export default StarbucksClient;
