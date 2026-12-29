import { StarbucksClient } from "../javascript/src/index.js";

const apiKey = process.env.CRAWLORA_API_KEY;
if (!apiKey) throw new Error("Set CRAWLORA_API_KEY before running this example.");
const client = new StarbucksClient({ apiKey });

  const menu = await client.menu({  });
  console.log("menu", menu);
  const stores = await client.stores({ place: "Seattle, WA" });
  console.log("stores", stores);
