import { StarbucksClient } from "../src/index.js";

const client = new StarbucksClient({ apiKey: "test-key" });
void client.nearestStore({"lat": 1, "lng": 1});
void client.request("starbucks-nearest-store", {"lat": 1, "lng": 1});
const streamResponse: Promise<Response> = client.request("starbucks-nearest-store", {"lat": 1, "lng": 1}, { responseType: "stream" });
const operationStream: Promise<Response> = client.operation("starbucks-nearest-store", {"lat": 1, "lng": 1}, { responseType: "stream" });
const directStream: Promise<Response> = client.nearestStore({"lat": 1, "lng": 1}, { responseType: "stream" });
void streamResponse; void operationStream; void directStream;
void client.request("starbucks-nearest-store", {"lat": 1, "lng": 1, "market": "us"}, { responseType: "text" });
const rawText: Promise<string> = client.request("starbucks-nearest-store", {"lat": 1, "lng": 1}, { responseType: "text" });
void rawText;


void client.menu();
void client.request("starbucks-menu");
// @ts-expect-error The selected operation requires its documented params.
void client.nearestStore();
