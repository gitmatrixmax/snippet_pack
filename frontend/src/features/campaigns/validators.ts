import { z } from "zod";

export const campaignSchema = z.object({
  name: z.string().min(2),
  external_id: z.string().min(1)
});
