import { FeverClient } from "../src/index.js";

const client = new FeverClient({ apiKey: "test-key" });
void client.cities({"query": "sample"});
void client.request("fever-cities", {"query": "sample"});
const streamResponse: Promise<Response> = client.request("fever-cities", {"query": "sample"}, { responseType: "stream" });
const operationStream: Promise<Response> = client.operation("fever-cities", {"query": "sample"}, { responseType: "stream" });
const directStream: Promise<Response> = client.cities({"query": "sample"}, { responseType: "stream" });
void streamResponse; void operationStream; void directStream;
void client.request("fever-cities", {"query": "sample", "locale": "sample"}, { responseType: "text" });
const rawText: Promise<string> = client.request("fever-cities", {"query": "sample"}, { responseType: "text" });
void rawText;


void client.topCities();
void client.request("fever-top-cities");
// @ts-expect-error The selected operation requires its documented params.
void client.cities();
