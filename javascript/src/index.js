import { groups } from "./operations.js";
import {
  CrawloraClient,
  CrawloraClientError,
  CrawloraError,
  CrawloraNetworkError,
  CrawloraServerError
} from "./client.js";

export class FeverClient extends CrawloraClient {
  constructor(options = {}) {
    super({ ...options, userAgent: options.userAgent ?? "crawlora-fever-js/0.3.0" });
    this["cities"] = (...args) => this.request("fever-cities", ...args);
    this["feed"] = (...args) => this.request("fever-feed", ...args);
    this["filters"] = (...args) => this.request("fever-filters", ...args);
    this["plan"] = (...args) => this.request("fever-plan", ...args);
    this["planPlaces"] = (...args) => this.request("fever-plan-places", ...args);
    this["planSimilar"] = (...args) => this.request("fever-plan-similar", ...args);
    this["plans"] = (...args) => this.request("fever-plans", ...args);
    this["topCities"] = (...args) => this.request("fever-top-cities", ...args);
  }
}

export { FeverClient as Client };
export {
  CrawloraClient,
  CrawloraClientError,
  CrawloraError,
  CrawloraNetworkError,
  CrawloraServerError
};
export { groups, operations, operationCount, OperationIds } from "./operations.js";
export const VERSION = "0.3.0";
export default FeverClient;
