export type Campaign = {
  id: number;
  name: string;
  external_id: string;
  created_at: string;
};

export type TopSpend = {
  campaign__id: number;
  campaign__name: string;
  spend_cents: number;
};
