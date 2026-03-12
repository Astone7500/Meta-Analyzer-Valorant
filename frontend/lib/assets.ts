export function normalizeSlug(value: string) {
  return value.trim().toLowerCase();
}

export function getAgentImage(agent: string) {
  return `/assets/agents/${normalizeSlug(agent)}.png`;
}

export function getMapImage(map: string) {
  return `/assets/maps/${normalizeSlug(map)}.jpg`;
}

export function getTierImage(tier: "S" | "A" | "B" | "C") {
  return `/assets/ui/tier-${tier.toLowerCase()}.png`;
}

export function getDisplayName(value: string) {
  const slug = normalizeSlug(value);

  const specialNames: Record<string, string> = {
    kayo: "KAY/O",
    killjoy: "Killjoy",
    brimstone: "Brimstone",
    deadlock: "Deadlock",
    clove: "Clove",
    cypher: "Cypher",
    gekko: "Gekko",
    harbor: "Harbor",
    omen: "Omen",
    phoenix: "Phoenix",
    reyna: "Reyna",
    sage: "Sage",
    skye: "Skye",
    sova: "Sova",
    tejo: "Tejo",
    veto: "Veto",
    vyse: "Vyse",
    waylay: "Waylay",
    yoru: "Yoru",
    astra: "Astra",
    breach: "Breach",
    chamber: "Chamber",
    fade: "Fade",
    iso: "Iso",
    jett: "Jett",
    neon: "Neon",
    raze: "Raze",
    viper: "Viper",
  };

  return specialNames[slug] || slug.charAt(0).toUpperCase() + slug.slice(1);
}