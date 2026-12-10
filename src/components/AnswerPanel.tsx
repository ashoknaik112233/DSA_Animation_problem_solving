import { useMemo, useState } from 'react';
import { Markdown, splitSections } from './Markdown';

type Tab = 'intuition' | 'approach' | 'dry' | 'complexity';
const TABS: { id: Tab; label: string }[] = [
  { id: 'intuition', label: 'Intuition' },
  { id: 'approach', label: 'Approach' },
  { id: 'dry', label: 'Dry run' },
  { id: 'complexity', label: 'Complexity' },
];
const LEVEL_HEADING: Record<string, string> = {
  'brute force idea': 'text-brute',
  'better idea': 'text-better',
  'optimal idea': 'text-optimal',
};

function tabFor(heading: string): Tab {
  const h = heading.toLowerCase();
  if (h.startsWith('intuition')) return 'intuition';
  if (h.startsWith('dry run')) return 'dry';
  if (h.startsWith('complexity') || h.startsWith('common pitfalls') || h.startsWith('similar')) return 'complexity';
  return 'approach';
}

export function AnswerPanel({ answer }: { answer: string }) {
  const [tab, setTab] = useState<Tab>('intuition');
  const sections = useMemo(() => splitSections(answer), [answer]);
  const visible = sections.filter((s) => tabFor(s.heading) === tab);
  return (
    <div>
      <div role="tablist" aria-label="Answer sections" className="mb-4 grid grid-cols-2 gap-1 rounded-2xl bg-surface2 p-1 sm:grid-cols-4">
        {TABS.map((t) => (
          <button
            key={t.id}
            role="tab"
            id={`tab-${t.id}`}
            aria-selected={tab === t.id}
            aria-controls={`panel-${t.id}`}
            type="button"
            onClick={() => setTab(t.id)}
            className={`min-h-[44px] rounded-xl px-2 text-sm font-medium transition-colors ${tab === t.id ? 'bg-surface shadow-soft' : 'text-muted hover:text-ink'}`}
          >
            {t.label}
          </button>
        ))}
      </div>
      <div role="tabpanel" id={`panel-${tab}`} aria-labelledby={`tab-${tab}`}>
        {visible.map((s) => (
          <section key={s.heading} className="mb-4">
            {s.heading && <h3 className={`mb-1 text-lg font-semibold ${LEVEL_HEADING[s.heading.toLowerCase()] ?? ''}`}>{s.heading}</h3>}
            <Markdown>{s.body}</Markdown>
          </section>
        ))}
        {visible.length === 0 && <p className="text-muted">This section has not been written yet.</p>}
      </div>
    </div>
  );
}
