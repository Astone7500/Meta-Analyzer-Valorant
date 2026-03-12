import Link from "next/link";
import Image from "next/image";
import AgentBadge from "@/components/AgentBadge";
import { getMapImage } from "@/lib/assets";
import type { MapMetaResponse } from "@/lib/api";

type MapCardProps = {
  map: MapMetaResponse;
};

export default function MapCard({ map }: MapCardProps) {
  return (
    <Link
      href={`/maps/${map.map.toLowerCase()}`}
      className="group relative overflow-hidden rounded-[28px] border border-white/10 bg-black/40 shadow-[0_10px_35px_rgba(0,0,0,0.35)] transition duration-300 hover:-translate-y-1 hover:border-red-500/40 hover:shadow-[0_20px_50px_rgba(255,0,0,0.15)]"
    >
      <div className="absolute inset-0">
        <Image
          src={getMapImage(map.map)}
          alt={map.map}
          fill
          className="object-cover opacity-45 transition duration-500 group-hover:scale-105 group-hover:opacity-60"
          sizes="(max-width: 768px) 100vw, 33vw"
        />
        <div className="absolute inset-0 bg-gradient-to-br from-black/80 via-black/60 to-red-950/35" />
        <div className="absolute inset-0 bg-[radial-gradient(circle_at_top_right,rgba(255,0,0,0.18),transparent_35%)]" />
      </div>

      <div className="relative z-10 flex min-h-[280px] flex-col justify-between p-5">
        <div className="flex items-start justify-between gap-4">
          <div>
            <p className="text-xs uppercase tracking-[0.22em] text-white/60">Map</p>
            <h3 className="mt-1 text-3xl font-bold text-white">{map.map}</h3>
          </div>

          <span className="rounded-full border border-white/15 bg-black/35 px-3 py-1 text-xs uppercase tracking-[0.16em] text-red-200 backdrop-blur-sm">
            {map.confidence}
          </span>
        </div>

        <div className="space-y-4">
          <div className="grid grid-cols-2 gap-3">
            <div className="rounded-2xl border border-white/10 bg-black/30 px-4 py-3 backdrop-blur-sm">
              <p className="text-xs uppercase tracking-[0.16em] text-white/55">ATK</p>
              <p className="mt-1 text-2xl font-semibold text-white">{map.atk_win_pct}%</p>
            </div>
            <div className="rounded-2xl border border-white/10 bg-black/30 px-4 py-3 backdrop-blur-sm">
              <p className="text-xs uppercase tracking-[0.16em] text-white/55">DEF</p>
              <p className="mt-1 text-2xl font-semibold text-white">{map.def_win_pct}%</p>
            </div>
          </div>

          <div>
            <p className="mb-2 text-xs uppercase tracking-[0.18em] text-white/60">
              Top agents
            </p>
            <div className="flex flex-wrap gap-2">
              {map.top_agents.slice(0, 3).map((agent) => (
                <AgentBadge
                  key={`${map.map}-${agent.agent}`}
                  agent={agent.agent}
                  compact
                />
              ))}
            </div>
          </div>
        </div>
      </div>
    </Link>
  );
}