import Image from "next/image";
import { getAgentImage, getDisplayName } from "@/lib/assets";

type AgentBadgeProps = {
  agent: string;
  value?: number | string;
  compact?: boolean;
};

export default function AgentBadge({
  agent,
  value,
  compact = false,
}: AgentBadgeProps) {
  const imageSrc = getAgentImage(agent);
  const label = getDisplayName(agent);

  if (compact) {
    return (
      <div className="flex items-center gap-2 rounded-full border border-white/10 bg-black/40 px-2.5 py-1.5 backdrop-blur-sm">
        <div className="relative h-7 w-7 overflow-hidden rounded-full border border-white/15">
          <Image
            src={imageSrc}
            alt={label}
            fill
            className="object-cover"
            sizes="28px"
          />
        </div>
        <span className="text-xs font-medium text-white/90">{label}</span>
      </div>
    );
  }

  return (
    <div className="flex min-w-[92px] flex-col items-center rounded-2xl border border-white/10 bg-white/5 px-3 py-3 text-center backdrop-blur-sm">
      <div className="relative mb-2 h-14 w-14 overflow-hidden rounded-xl border border-white/10 bg-black/40">
        <Image
          src={imageSrc}
          alt={label}
          fill
          className="object-cover"
          sizes="56px"
        />
      </div>
      <p className="text-sm font-semibold text-white">{label}</p>
      {value !== undefined ? (
        <p className="mt-1 text-xs text-red-300">{value}</p>
      ) : null}
    </div>
  );
}