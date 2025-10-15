import { useQuery } from "@tanstack/react-query";
import { fetchTopSpend, listCampaigns } from "../api";

export function Dashboard() {
  const { data: campaigns } = useQuery({ queryKey: ["campaigns"], queryFn: listCampaigns });
  const { data: topSpend } = useQuery({ queryKey: ["top-spend"], queryFn: () => fetchTopSpend(5) });

  return (
    <div className="p-6 space-y-6">
      <h1 className="text-2xl font-semibold">Analytics Overview</h1>

      <section>
        <h2 className="text-lg font-medium">Campaigns</h2>
        <ul className="list-disc ml-6">
          {campaigns?.map((c) => (
            <li key={c.id}>{c.name}</li>
          ))}
        </ul>
      </section>

      <section>
        <h2 className="text-lg font-medium">Top Spend</h2>
        <table>
          <thead><tr><th>Campaign</th><th>Spend (cents)</th></tr></thead>
          <tbody>
            {topSpend?.map((t) => (
              <tr key={t.campaign__id}><td>{t.campaign__name}</td><td>{t.spend_cents}</td></tr>
            ))}
          </tbody>
        </table>
      </section>
    </div>
  );
}
