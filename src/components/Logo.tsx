import { Link } from 'react-router-dom';

export function LogoMark({ size = 32 }: { size?: number }) {
  return (
    <svg width={size} height={size} viewBox="0 0 64 64" aria-hidden="true">
      <rect x="1" y="1" width="62" height="62" rx="16" className="fill-surface2 stroke-line" strokeWidth="2" />
      <path d="M14 44 C 24 44, 24 20, 32 20 S 40 44, 50 44" fill="none" className="stroke-ink" strokeOpacity=".35" strokeWidth="4" strokeLinecap="round" />
      <circle cx="14" cy="44" r="6" className="fill-brute" />
      <circle cx="32" cy="20" r="6" className="fill-better" />
      <circle cx="50" cy="44" r="6" className="fill-optimal" />
    </svg>
  );
}

export function Logo() {
  return (
    <Link to="/" className="flex min-h-[44px] items-center gap-2.5 rounded-xl pr-2 font-semibold tracking-tight" aria-label="Code Flow home">
      <LogoMark />
      <span className="text-lg">
        Code<span className="text-muted">·</span>Flow
      </span>
    </Link>
  );
}
