import ReactMarkdown, { type Components } from 'react-markdown';
import rehypeSanitize from 'rehype-sanitize';
import remarkGfm from 'remark-gfm';

const components: Components = {
  h2: ({ children }) => <h2 className="mb-2 mt-6 text-xl font-semibold first:mt-0">{children}</h2>,
  h3: ({ children }) => <h3 className="mb-2 mt-5 text-base font-semibold first:mt-0">{children}</h3>,
  p: ({ children }) => <p className="my-3 leading-relaxed">{children}</p>,
  ul: ({ children }) => <ul className="my-3 list-disc space-y-1 pl-5">{children}</ul>,
  ol: ({ children }) => <ol className="my-3 list-decimal space-y-1 pl-5">{children}</ol>,
  a: ({ children, href }) => (
    <a href={href} className="text-brand underline-offset-2 hover:underline" target={href?.startsWith('http') ? '_blank' : undefined} rel="noreferrer noopener">
      {children}
    </a>
  ),
  code: ({ children, className }) =>
    className ? (
      <code className={`${className} font-mono text-[13px]`}>{children}</code>
    ) : (
      <code className="rounded-md bg-surface2 px-1.5 py-0.5 font-mono text-[0.85em]">{children}</code>
    ),
  pre: ({ children }) => <pre className="my-3 overflow-x-auto rounded-2xl border border-line bg-surface2 p-3">{children}</pre>,
  table: ({ children }) => (
    <div className="my-4 overflow-x-auto rounded-2xl border border-line">
      <table className="w-full border-collapse text-sm">{children}</table>
    </div>
  ),
  th: ({ children }) => <th className="border-b border-line bg-surface2 px-3 py-2 text-left font-semibold">{children}</th>,
  td: ({ children }) => <td className="border-b border-line/60 px-3 py-2 align-top">{children}</td>,
  strong: ({ children }) => <strong className="font-semibold">{children}</strong>,
  blockquote: ({ children }) => <blockquote className="my-3 border-l-4 border-line pl-3 text-muted">{children}</blockquote>,
};

/** Renders markdown safely: raw HTML is not allowed and the output is sanitised. */
export function Markdown({ children }: { children: string }) {
  return (
    <div className="text-[15px]">
      <ReactMarkdown remarkPlugins={[remarkGfm]} rehypePlugins={[rehypeSanitize]} components={components}>
        {children}
      </ReactMarkdown>
    </div>
  );
}

/** Split markdown into sections by `## ` headings. */
export function splitSections(md: string): { heading: string; body: string }[] {
  const out: { heading: string; body: string }[] = [];
  let current: { heading: string; body: string[] } | null = null;
  for (const line of md.split('\n')) {
    const m = /^##\s+(.+?)\s*$/.exec(line);
    if (m) {
      if (current) out.push({ heading: current.heading, body: current.body.join('\n').trim() });
      current = { heading: m[1], body: [] };
    } else if (current) current.body.push(line);
    else if (line.trim()) current = { heading: '', body: [line] };
  }
  if (current) out.push({ heading: current.heading, body: current.body.join('\n').trim() });
  return out;
}

/** Markdown for a short value: no paragraph margins, so it sits inline in a row. */
const inlineComponents: Components = { ...components, p: ({ children }) => <>{children}</> };
function InlineMarkdown({ children }: { children: string }) {
  return (
    <ReactMarkdown remarkPlugins={[remarkGfm]} rehypePlugins={[rehypeSanitize]} components={inlineComponents}>
      {children}
    </ReactMarkdown>
  );
}

interface Example {
  title: string;
  rows: { label: string; text: string }[];
}

const ROW = /^(Input|Output|Why|Explanation|Note)\s*:\s*(.*)$/i;

/** Pull "### Examples" out of a question: `**Example N**` blocks with `Input:` / `Output:` / `Why:` lines. */
function splitExamples(md: string): { before: string; examples: Example[]; after: string } | null {
  const start = /^###\s+Examples?\s*$/im.exec(md);
  if (!start) return null;
  const bodyStart = start.index + start[0].length;
  const next = /^#{2,3}\s+/m.exec(md.slice(bodyStart));
  const bodyEnd = next ? bodyStart + next.index : md.length;
  const body = md.slice(bodyStart, bodyEnd);

  const examples: Example[] = [];
  let current: Example | null = null;
  for (const raw of body.split('\n')) {
    const line = raw.trim();
    if (!line) continue;
    const head = /^\*\*(Example\s*\d*)\*\*\s*:?\s*$/i.exec(line);
    if (head) {
      current = { title: head[1], rows: [] };
      examples.push(current);
      continue;
    }
    if (!current) return null; // text before the first example: not our format
    const row = ROW.exec(line);
    if (row) current.rows.push({ label: row[1][0].toUpperCase() + row[1].slice(1).toLowerCase(), text: row[2] });
    else if (current.rows.length) current.rows[current.rows.length - 1].text += ` ${line}`;
    // An unlabelled first line ("Same flights, `k = 2`") describes the input.
    else current.rows.push({ label: 'Input', text: line });
  }
  if (!examples.length || examples.some((e) => !e.rows.length)) return null;
  return { before: md.slice(0, start.index), examples, after: md.slice(bodyEnd) };
}

/** A problem statement, with its examples drawn as aligned Input / Output / Why cards. */
export function QuestionMarkdown({ children }: { children: string }) {
  const parts = splitExamples(children);
  if (!parts) return <Markdown>{children}</Markdown>;
  return (
    <div className="text-[15px]">
      <Markdown>{parts.before}</Markdown>
      <h3 className="mb-3 mt-6 text-base font-semibold">Examples</h3>
      <div className="space-y-3">
        {parts.examples.map((ex) => (
          <section key={ex.title} className="overflow-hidden rounded-xl border border-line bg-surface2/40" aria-label={ex.title}>
            <h4 className="border-b border-line bg-surface2/60 px-3.5 py-1.5 text-xs font-semibold uppercase tracking-wider text-muted">{ex.title}</h4>
            <dl className="grid grid-cols-[3.4rem_minmax(0,1fr)] gap-x-2.5 gap-y-2 px-3.5 py-3 text-sm">
              {ex.rows.map((r, i) => (
                <div key={i} className="contents">
                  <dt className={`pt-0.5 text-xs font-semibold ${r.label === 'Output' ? 'text-solved' : r.label === 'Input' ? 'text-accent' : 'text-muted'}`}>
                    {r.label}
                  </dt>
                  <dd className={`min-w-0 break-words leading-relaxed ${r.label === 'Why' || r.label === 'Explanation' || r.label === 'Note' ? 'text-muted' : ''}`}>
                    <InlineMarkdown>{r.text}</InlineMarkdown>
                  </dd>
                </div>
              ))}
            </dl>
          </section>
        ))}
      </div>
      <Markdown>{parts.after}</Markdown>
    </div>
  );
}
