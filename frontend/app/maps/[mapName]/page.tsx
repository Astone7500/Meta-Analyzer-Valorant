import Image from "next/image";
import Link from "next/link";
import { notFound } from "next/navigation";

import AgentBadge from "@/components/AgentBadge";
import TierList from "@/components/TierList";
import { getMap } from "@/lib/api";
import { getMapImage } from "@/lib/assets";

type PageProps = {
  params: Promise<{ mapName: string }>;
};

function titleCaseMapName(value: string) {
  return value.charAt(0).toUpperCase() + value.slice(1).toLowerCase();
}

export default async function MapPage({ params }: PageProps) {
  const { mapName } = await params;

  let map;
  try {
    map = await getMap(titleCaseMapName(mapName));
  } catch {
    notFound();
  }

  return (
    <main className="min-h-screen text-white">
      <div className="mx-auto max-w-7xl px-6 py-8 md:px-8 lg:px-10">
        <Link
          href="/"
          className="mb-5 inline-flex items-center rounded-full border border-white/10 bg-white/5 px-4 py-2 text-sm text-white/75 transition hover:border-red-500/30 hover:text-white"
        >
          ← Back to overview
        </Link>

        <section className="relative overflow-hidden rounded-[36px] border border-red-500/20 shadow-[0_0_70px_rgba(255,0,0,0.10)]">
          <div className="absolute inset-0">
            <Image
              src={getMapImage(map.map)}
              alt={map.map}
              fill
              className="object-cover opacity-55"
              sizes="100vw"
              priority
            />
            <div className="absolute inset-0 bg-gradient-to-br from-black/85 via-black/60 to-red-950/40" />
            <div className="absolute inset-0 bg-[radial-gradient(circle_at_top_right,rgba(255,0,0,0.22),transparent_28%)]" />
          </div>

          <div className="relative z-10 px-6 py-10 md:px-10 md:py-14">
            <p className="text-xs uppercase tracking-[0.28em] text-red-300">Map report</p>
            <h1 className="mt-2 text-5xl font-black md:text-6xl">{map.map}</h1>
            <p className="mt-4 max-w-2xl text-white/70">
              Full map-specific breakdown of picks, comps, and tier strength from the
              current event sample.
            </p>

            <div className="mt-8 grid gap-4 md:grid-cols-5">
              <div className="rounded-2xl border border-white/10 bg-black/25 p-5 backdrop-blur-sm">
                <p className="text-xs uppercase tracking-[0.16em] text-white/50">Maps played</p>
                <p className="mt-2 text-3xl font-black">{map.maps_played}</p>
              </div>
              <div className="rounded-2xl border border-white/10 bg-black/25 p-5 backdrop-blur-sm">
                <p className="text-xs uppercase tracking-[0.16em] text-white/50">Confidence</p>
                <p className="mt-2 text-2xl font-black capitalize text-red-200">{map.confidence}</p>
              </div>
              <div className="rounded-2xl border border-white/10 bg-black/25 p-5 backdrop-blur-sm">
                <p className="text-xs uppercase tracking-[0.16em] text-white/50">ATK win</p>
                <p className="mt-2 text-3xl font-black">{map.atk_win_pct}%</p>
              </div>
              <div className="rounded-2xl border border-white/10 bg-black/25 p-5 backdrop-blur-sm">
                <p className="text-xs uppercase tracking-[0.16em] text-white/50">DEF win</p>
                <p className="mt-2 text-3xl font-black">{map.def_win_pct}%</p>
              </div>
              <div className="rounded-2xl border border-white/10 bg-black/25 p-5 backdrop-blur-sm">
                <p className="text-xs uppercase tracking-[0.16em] text-white/50">Tendency</p>
                <p className="mt-2 text-base font-bold capitalize text-white">{map.map_tendency}</p>
              </div>
            </div>
          </div>
        </section>

        <section className="mt-8 grid gap-6 xl:grid-cols-[1.1fr_0.9fr]">
          <div className="rounded-[28px] border border-white/10 bg-white/5 p-6 backdrop-blur-sm">
            <div className="mb-5 flex items-center justify-between">
              <h2 className="text-2xl font-bold">Top agents on {map.map}</h2>
              <span className="rounded-full border border-red-400/20 bg-red-500/10 px-3 py-1 text-xs uppercase tracking-[0.24em] text-red-300">
                Current picks
              </span>
            </div>

            <div className="flex flex-wrap gap-3">
              {map.top_agents.map((agent) => (
                <AgentBadge
                  key={`${map.map}-${agent.agent}`}
                  agent={agent.agent}
                  value={`${agent.pick_rate}%`}
                />
              ))}
            </div>
          </div>

          <div className="rounded-[28px] border border-white/10 bg-white/5 p-6 backdrop-blur-sm">
            <div className="mb-5 flex items-center justify-between">
              <h2 className="text-2xl font-bold">Most common comps</h2>
              <span className="rounded-full border border-white/10 bg-black/30 px-3 py-1 text-xs uppercase tracking-[0.16em] text-white/60">
                Frequency
              </span>
            </div>

            <div className="space-y-3">
              {map.top_comps.map((comp, index) => (
                <div
                  key={`${comp.comp}-${index}`}
                  className="rounded-2xl border border-white/10 bg-black/25 px-4 py-4"
                >
                  <div className="mb-2 flex items-center justify-between">
                    <p className="text-sm uppercase tracking-[0.16em] text-white/45">
                      #{index + 1}
                    </p>
                    <p className="rounded-full border border-red-400/20 bg-red-500/10 px-2.5 py-1 text-xs font-semibold text-red-200">
                      {comp.count}
                    </p>
                  </div>
                  <p className="text-base font-medium text-white/95">{comp.comp}</p>
                </div>
              ))}
            </div>
          </div>
        </section>

        {map.agent_pick_rates ? (
          <section className="mt-8">
            <TierList
              title={`${map.map} agent tier list`}
              agentPickRates={map.agent_pick_rates}
            />
          </section>
        ) : null}
      </div>
    </main>
  );
}