/** Stable colour per pointer name (Tailwind classes spelled out for the JIT). */
const GROUPS: [string[], string, string][] = [
  [['i', 'l', 'left', 'lo', 'low', 'start', 'slow', 'r', 'row'], 'bg-sky-500 text-white', 'text-sky-500'],
  [['j', 'right', 'hi', 'high', 'end', 'fast', 'c', 'col'], 'bg-pink-500 text-white', 'text-pink-500'],
  [['mid', 'k'], 'bg-emerald-500 text-white', 'text-emerald-500'],
];

export function pointerBadge(name: string): string {
  if (name === 'r') return 'bg-pink-500 text-white';
  for (const [names, cls] of GROUPS) if (names.includes(name)) return cls;
  return 'bg-violet-500 text-white';
}

export function pointerText(name: string): string {
  if (name === 'r') return 'text-pink-500';
  for (const [names, , cls] of GROUPS) if (names.includes(name)) return cls;
  return 'text-violet-500';
}
