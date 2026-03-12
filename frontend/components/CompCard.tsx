import Image from "next/image";
import { getAgentImage, getDisplayName } from "@/lib/assets";

type CompCardProps = {
  comp: string;
  count?: number;
  title?: string;
};

export default function CompCard({ comp, count, title }: CompCardProps) {
  const agents = comp.split("/").map((a) => a.trim()).filter(Boolean);

  return (
    <div className="rounded-[24px] border border-white/10 bg-white/5 p-4 backdrop-blur-sm">
      <div className="mb-3 flex items-center justify-between">
        <div>
          <p className="text-sm font-semibold text-white">
            {title || "Popular comp"}
          </p>
          {count !== undefined ? (
            <p className="text-xs text-red-300">
              Seen {count} time{count === 1 ? "" : "s"}
            </p>
          ) : null}
        </div>

        {count !== undefined ? (
          <span className="rounded-full border border-red-400/20 bg-red-500/10 px-2.5 py-1 text-xs font-semibold text-red-200">
            {count}
          </span>
        ) : null}
      </div>

      <div className="flex flex-wrap gap-3">
        {agents.map((agent) => (
          <div
            key={`${comp}-${agent}`}
            className="flex min-w-[76px] flex-col items-center rounded-2xl border border-white/8 bg-black/25 px-2 py-3"
          >
            <div className="relative h-12 w-12 overflow-hidden rounded-xl border border-white/10 bg-black/40">
              <Image
                src={getAgentImage(agent)}
                alt={getDisplayName(agent)}
                fill
                className="object-cover"
                sizes="48px"
              />
            </div>

            <p className="mt-2 text-xs font-medium text-white/90">
              {getDisplayName(agent)}
            </p>
          </div>
        ))}
      </div>
    </div>
  );
}
