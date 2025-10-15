import { client } from "../../lib/apiClient";
import { Campaign, TopSpend } from "./types";

export async function listCampaigns(): Promise<Campaign[]> {
  const { data } = await client.get("/campaigns/");
  return data.results ?? data;
}

export async function fetchTopSpend(limit = 10): Promise<TopSpend[]> {
  const { data } = await client.get(`/campaigns/top_spend?limit=${limit}`);
  return data;
}
