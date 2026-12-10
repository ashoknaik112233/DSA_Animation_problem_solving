import type { ReactNode } from 'react';

export function Panel({ name, meta, children, changed }: { name: string; meta?: string; children: ReactNode; changed?: boolean }) {
  return (
    <section className="rounded-2xl border border-line bg-bg/60 p-3" aria-label={`${name}${meta ? `, ${meta}` : ''}`}>
      <header className="mb-2 flex items-center gap-2">
        <span className={`font-mono text-sm font-semibold ${changed ? 'text-brand' : ''}`}>{name}</span>
        {meta && <span className="text-xs text-muted">{meta}</span>}
      </header>
      {children}
    </section>
  );
}
