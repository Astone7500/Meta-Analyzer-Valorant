import Image from "next/image";
import AgentBadge from "@/components/AgentBadge";
import { getTierImage } from "@/lib/assets";

type TierName = "S" | "A" | "B" | "C";

type TierListProps = {
  agentPickRates: Record<string, number>;
  title?: string;
};

function tierFromPickRate(pct: number): TierName | null {
  if (pct >= 70) return "S";
  if (pct >= 50) return "A";
  if (pct >= 30) return "B";
  if (pct > 0) return "C";
  return null;
}

function buildTierGroups(agentPickRates: Record<string, number>) {
  const tiers: Record<TierName, Array<[string, number]>> = {
    S: [],
    A: [],
    B: [],
    C: [],
  };

  const sorted = Object.entries(agentPickRates).sort((a, b) => b[1] - a[1]);

  for (const [agent, pct] of sorted) {
    const tier = tierFromPickRate(pct);
    if (!tier) continue;
    tiers[tier].push([agent, pct]);
  }

  return tiers;
}

export default function TierList({ agentPickRates, title }: TierListProps) {
  const tiers = buildTierGroups(agentPickRates);

  return (
    <section className="rounded-[28px] border border-red-500/20 bg-white/5 p-6 shadow-[0_0_40px_rgba(255,0,0,0.08)] backdrop-blur-sm">
      {title ? (
        <div className="mb-5 flex items-center justify-between">
          <h2 className="text-2xl font-bold text-white">{title}</h2>
          <span className="rounded-full border border-red-400/20 bg-red-500/10 px-3 py-1 text-xs uppercase tracking-[0.24em] text-red-300">
            Meta tiers
          </span>
        </div>
      ) : null}

      <div className="space-y-4">
        {(["S", "A", "B", "C"] as TierName[]).map((tier) => {
          const items = tiers[tier];
          if (!items.length) return null;

          return (
            <div
              key={tier}
              className="grid gap-4 rounded-2xl border border-white/8 bg-black/25 p-4 md:grid-cols-[110px_1fr]"
            >
              <div className="flex flex-col items-center justify-center rounded-2xl border border-white/8 bg-black/30 p-3">
                <div className="relative h-16 w-16">
                  <Image
                    src={getTierImage(tier)}
                    alt={`${tier} tier`}
                    fill
                    className="object-contain"
                    sizes="64px"
                  />
                </div>
                <p className="mt-2 text-sm font-semibold text-white/80">{tier} Tier</p>
              </div>

              <div className="flex flex-wrap gap-3">
                {items.map(([agent, pct]) => (
                  <AgentBadge
                    key={`${tier}-${agent}`}
                    agent={agent}
                    value={`${pct}%`}
                  />
                ))}
              </div>
            </div>
          );
        })}
      </div>
    </section>
  );
}