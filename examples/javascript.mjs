import { FeverClient } from "../javascript/src/index.js";

const apiKey = process.env.CRAWLORA_API_KEY;
if (!apiKey) throw new Error("Set CRAWLORA_API_KEY before running this example.");
const client = new FeverClient({ apiKey });

  const topCities = await client.topCities({  });
  console.log("topCities", topCities);
  const cities = await client.cities({ query: "New York" });
  console.log("cities", cities);
