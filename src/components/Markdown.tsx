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
