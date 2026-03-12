import AgentBadge from "@/components/AgentBadge";
import CompCard from "@/components/CompCard";
import MapCard from "@/components/MapCard";
import TierList from "@/components/TierList";
import { getOverview, getMaps } from "@/lib/api";

export default async function HomePage() {
  const overview = await getOverview();
  const maps = await getMaps();

  return (
    <main className="min-h-screen text-white">
      <div className="mx-auto max-w-7xl px-6 py-8 md:px-8 lg:px-10">
        <section className="relative overflow-hidden rounded-[36px] border border-red-500/20 bg-gradient-to-br from-zinc-950 via-black to-zinc-900 px-6 py-10 shadow-[0_0_70px_rgba(255,0,0,0.08)] md:px-10 md:py-12">
          <div className="absolute inset-0 bg-[radial-gradient(circle_at_top_right,rgba(255,0,0,0.16),transparent_28%)]" />

          <div className="relative z-10">
            <p className="mb-3 text-xs uppercase tracking-[0.3em] text-red-300">
              Valorant Meta Analyzer
            </p>

            <h1 className="max-w-3xl text-4xl font-black leading-tight md:text-6xl">
              Find the best picks for the current pro meta.
            </h1>

            <p className="mt-4 max-w-2xl text-base text-white/70 md:text-lg">
              See what agents are strongest overall, which comps teams are using,
              and which picks are best on each map.
            </p>

            <div className="mt-8 grid gap-4 md:grid-cols-3">
              <div className="rounded-2xl border border-white/10 bg-white/5 p-5 backdrop-blur-sm">
                <p className="text-xs uppercase tracking-[0.16em] text-white/50">
                  Current event
                </p>
                <p className="mt-2 text-lg font-bold text-white">
                  {overview.event}
                </p>
              </div>

              <div className="rounded-2xl border border-white/10 bg-white/5 p-5 backdrop-blur-sm">
                <p className="text-xs uppercase tracking-[0.16em] text-white/50">
                  Overall style
                </p>
                <p className="mt-2 text-lg font-bold capitalize text-red-200">
                  {overview.map_tendency}
                </p>
              </div>

              <div className="rounded-2xl border border-white/10 bg-white/5 p-5 backdrop-blur-sm">
                <p className="text-xs uppercase tracking-[0.16em] text-white/50">
                  Win split
                </p>
                <p className="mt-2 text-lg font-bold text-white">
                  ATK {overview.atk_win_pct}% / DEF {overview.def_win_pct}%
                </p>
              </div>
            </div>
          </div>
        </section>

        <section className="mt-8 rounded-[28px] border border-white/10 bg-white/5 p-6 backdrop-blur-sm">
          <div className="mb-5 flex items-center justify-between">
            <h2 className="text-2xl font-bold">Best overall picks</h2>
            <span className="rounded-full border border-red-400/20 bg-red-500/10 px-3 py-1 text-xs uppercase tracking-[0.24em] text-red-300">
              Current meta
            </span>
          </div>

          <div className="flex flex-wrap gap-3">
            {overview.top_agents.slice(0, 10).map((agent) => (
              <AgentBadge
                key={agent.agent}
                agent={agent.agent}
                value={`${agent.pick_rate}%`}
              />
            ))}
          </div>
        </section>

        <section className="mt-8">
          <TierList
            title="Overall agent tier list"
            agentPickRates={overview.agent_pick_rates}
          />
        </section>

        <section className="mt-8 rounded-[28px] border border-white/10 bg-white/5 p-6 backdrop-blur-sm">
          <div className="mb-5 flex items-center justify-between">
            <h2 className="text-2xl font-bold">Popular team comps</h2>
            <span className="rounded-full border border-white/10 bg-black/30 px-3 py-1 text-xs uppercase tracking-[0.16em] text-white/60">
              Most played
            </span>
          </div>

          <div className="grid gap-4 lg:grid-cols-2">
            {overview.top_comps.slice(0, 4).map((comp, index) => (
              <CompCard
                key={`${comp.comp}-${index}`}
                comp={comp.comp}
                count={comp.count}
                title={`Comp ${index + 1}`}
              />
            ))}
          </div>
        </section>

        <section className="mt-8">
          <div className="mb-5 flex items-center justify-between">
            <div>
              <p className="text-xs uppercase tracking-[0.24em] text-red-300">
                Map selector
              </p>
              <h2 className="mt-2 text-3xl font-black">Choose your map</h2>
            </div>
            <p className="hidden text-sm text-white/50 md:block">
              Open a full guide for agents, comps, and tier picks.
            </p>
          </div>

          <div className="grid gap-5 md:grid-cols-2 xl:grid-cols-3">
            {maps.map((map) => (
              <MapCard key={map.map} map={map} />
            ))}
          </div>
        </section>
      </div>
    </main>
  );
}
