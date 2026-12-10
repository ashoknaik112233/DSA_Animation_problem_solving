import ReactMarkdown, { type Components } from 'react-markdown';
import rehypeSanitize from 'rehype-sanitize';
import remarkGfm from 'remark-gfm';
import { splitExamples } from '../lib/markdownParts';

export { splitSections } from '../lib/markdownParts';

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


/** Markdown for a short value: no paragraph margins, so it sits inline in a row. */
const inlineComponents: Components = { ...components, p: ({ children }) => <>{children}</> };
function InlineMarkdown({ children }: { children: string }) {
  return (
    <ReactMarkdown remarkPlugins={[remarkGfm]} rehypePlugins={[rehypeSanitize]} components={inlineComponents}>
      {children}
    </ReactMarkdown>
  );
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
