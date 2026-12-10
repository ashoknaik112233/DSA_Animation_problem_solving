import { Link } from 'react-router-dom';
import { ArrowRightIcon } from '../components/Icons';
import { PageTransition } from '../components/PageTransition';
import { useDocumentMeta } from '../hooks/useDocumentMeta';
import { useIndex } from '../hooks/useIndex';
import { FEEDBACK_URL, REPO_URL } from '../lib/site';

const levels = [
  { name: 'Brute', cls: 'text-brute', bar: 'bg-brute', text: 'The straightforward idea that works, usually by checking everything.' },
  { name: 'Better', cls: 'text-better', bar: 'bg-better', text: 'One key insight that removes the biggest waste.' },
  { name: 'Optimal', cls: 'text-optimal', bar: 'bg-optimal', text: 'The answer an interviewer hopes for, and why it is the best you can do.' },
];

const steps = [
  {
    title: 'Python runs in your browser',
    text: 'The first problem you open downloads a Python runtime (about 11 MB, saved for next time). The real solution code runs on your machine, not on a server.',
  },
  {
    title: 'Every line is recorded',
    text: 'A tracer notes each line as it runs, with a snapshot of every variable at that moment.',
  },
  {
    title: 'Variables are drawn',
    text: 'Lists become cells with pointer badges, maps and sets become chips, 2-D lists become grids, and linked nodes become boxes and arrows.',
  },
  {
    title: 'You try it yourself',
    text: 'Change the input, or write your own solution under "Your code" and watch it run against the same examples.',
  },
];

function Section({ eyebrow, title, children }: { eyebrow: string; title: string; children: React.ReactNode }) {
  return (
    <section className="mt-16 2xl:mt-20">
      <p className="mb-1 font-mono text-xs uppercase tracking-widest text-accent">{eyebrow}</p>
      <h2 className="mb-6 text-2xl font-bold tracking-tight sm:text-3xl">{title}</h2>
      {children}
    </section>
  );
}

export default function About() {
  useDocumentMeta('About', 'What Code Flow is, how the line-by-line animations work, and how your data is kept.');
  const { problems, topics } = useIndex();

  const facts = [
    { value: problems.length || 150, label: 'classic problems' },
    { value: topics.length || 16, label: 'roadmap stations' },
    { value: 'Free', label: 'no account needed' },
    { value: 'Local', label: 'runs in your browser' },
  ];

  return (
    <PageTransition className="shell pb-24 pt-10 lg:pt-16">
      {/* Intro */}
      <header className="grid items-end gap-10 lg:grid-cols-12">
        <div className="lg:col-span-7">
          <p className="mb-3 font-mono text-xs uppercase tracking-widest text-accent">// about</p>
          <h1 className="text-4xl font-extrabold leading-[1.05] tracking-tight sm:text-5xl 2xl:text-6xl">
            Learn algorithms by <span className="text-gradient">watching them run</span>.
          </h1>
          <p className="mt-5 max-w-2xl text-lg leading-relaxed text-muted">
            Code Flow is a free learning site for the classic problems that come up in coding interviews. Instead of reading a finished solution, you
            watch it run: every line, every variable, every pointer move. You see how a slow idea turns into a fast one.
          </p>
        </div>
        <dl className="grid grid-cols-2 gap-3 lg:col-span-5">
          {facts.map((f) => (
            <div key={f.label} className="card flex flex-col-reverse p-4">
              <dt className="mt-0.5 text-xs text-muted">{f.label}</dt>
              <dd className="font-mono text-2xl font-semibold">{f.value}</dd>
            </div>
          ))}
        </dl>
      </header>

      {/* Three levels */}
      <Section eyebrow="// the method" title="Three solutions for every problem">
        <div className="grid gap-4 md:grid-cols-3">
          {levels.map((l, i) => (
            <div key={l.name} className="card relative overflow-hidden p-5">
              <span className={`absolute inset-x-0 top-0 h-1 ${l.bar}`} aria-hidden="true" />
              <p className="font-mono text-xs text-muted">Level {i + 1}</p>
              <h3 className={`mt-1 text-xl font-bold ${l.cls}`}>{l.name}</h3>
              <p className="mt-2 text-sm leading-relaxed text-muted">{l.text}</p>
            </div>
          ))}
        </div>
        <p className="mt-4 max-w-3xl text-sm leading-relaxed text-muted">
          All three run on the same input, and the step counter shows how much work each one does, so the speed-up is something you can see rather than
          take on trust. The written explanation stays hidden until you open the <span className="text-ink">Answer</span> tab, so you can try first.
        </p>
      </Section>

      {/* How it works */}
      <Section eyebrow="// under the hood" title="How the animation works">
        <ol className="grid gap-4 sm:grid-cols-2 xl:grid-cols-4">
          {steps.map((s, i) => (
            <li key={s.title} className="card p-5">
              <span className="flex h-8 w-8 items-center justify-center rounded-full bg-brand/15 font-mono text-sm font-semibold text-brand">{i + 1}</span>
              <h3 className="mt-3 font-semibold">{s.title}</h3>
              <p className="mt-1.5 text-sm leading-relaxed text-muted">{s.text}</p>
            </li>
          ))}
        </ol>
        <p className="mt-4 max-w-3xl rounded-xl border border-line bg-surface2/40 px-4 py-3 text-sm leading-relaxed text-muted">
          <span className="font-semibold text-ink">Reading the step count: </span>a step is one executed Python line. Work done inside built-ins such as{' '}
          <code className="rounded bg-surface2 px-1 font-mono text-[0.85em] text-ink">sorted()</code> counts as one step, so read it together with the time
          complexity.
        </p>
      </Section>

      {/* Data and content */}
      <Section eyebrow="// the fine print" title="Your data and our content">
        <div className="grid gap-4 md:grid-cols-2">
          <div className="card p-6">
            <h3 className="font-semibold">Your data stays with you</h3>
            <p className="mt-2 text-sm leading-relaxed text-muted">
              There are no accounts and no tracking. Your progress, bookmarks and the code you write are saved only in this browser. Clearing your browser
              data resets them. To keep them safe or move them to another browser, use Back up progress on the home page.
            </p>
          </div>
          <div className="card p-6">
            <h3 className="font-semibold">Written in our own words</h3>
            <p className="mt-2 text-sm leading-relaxed text-muted">
              Every problem statement here is written in our own words, with our own examples. Each problem keeps its usual number and title and links to the
              original page, so you can practise and submit there. Code Flow is not affiliated with LeetCode.
            </p>
          </div>
          <div className="card p-6 md:col-span-2">
            <h3 className="font-semibold">Found a mistake?</h3>
            <p className="mt-2 text-sm leading-relaxed text-muted">
              If an explanation is wrong or unclear, or you would like a problem added, please{' '}
              <a href={FEEDBACK_URL} target="_blank" rel="noreferrer noopener" className="text-accent hover:underline">
                open an issue
              </a>
              . Every problem page also has a "Report it" link. The code is MIT licensed and{' '}
              <a href={REPO_URL} target="_blank" rel="noreferrer noopener" className="text-accent hover:underline">
                open source
              </a>
              .
            </p>
          </div>
        </div>
      </Section>

      <div className="mt-16 flex flex-wrap items-center gap-3">
        <Link to="/" className="btn-solid h-12 px-5">
          Open the roadmap <ArrowRightIcon size={16} />
        </Link>
        <Link to="/problems" className="btn-ghost h-12 px-5">
          Browse every problem
        </Link>
      </div>
    </PageTransition>
  );
}
