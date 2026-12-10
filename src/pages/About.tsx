import { Link } from 'react-router-dom';
import { PageTransition } from '../components/PageTransition';
import { useDocumentMeta } from '../hooks/useDocumentMeta';

export default function About() {
  useDocumentMeta('About', 'What Code Flow is, how the line-by-line animations work, and how the content is written.');
  return (
    <PageTransition className="mx-auto max-w-3xl px-5 pb-24 pt-10">
      <h1 className="text-4xl font-bold tracking-tight">About Code Flow</h1>
      <div className="mt-6 space-y-8 text-[17px] leading-relaxed">
        <section>
          <p>
            Code Flow is a free learning site for the classic algorithm problems that show up in coding interviews. The goal is
            simple: instead of reading a solution, you <em>watch it run</em> – every line, every variable, every pointer move –
            and you see how a slow idea turns into a fast one.
          </p>
        </section>
        <section>
          <h2 className="mb-2 text-2xl font-semibold">Three levels for every problem</h2>
          <ul className="space-y-2">
            <li><span className="font-semibold text-brute">Brute</span> – the straightforward idea that works, usually by checking everything.</li>
            <li><span className="font-semibold text-better">Better</span> – one key insight that removes the biggest waste.</li>
            <li><span className="font-semibold text-optimal">Optimal</span> – the answer an interviewer hopes for, with the reason it is the best.</li>
          </ul>
          <p className="mt-3">
            All three levels run on the same input, and the step counter shows how much work each one does, so the speed-up is
            something you can see rather than take on trust.
          </p>
        </section>
        <section>
          <h2 className="mb-2 text-2xl font-semibold">How the animation works</h2>
          <p>
            When you open a problem, your browser downloads a small Python runtime (Pyodide, Python compiled to WebAssembly) and
            runs the real solution file inside a background worker. A tracer records every executed line together with a
            snapshot of the local variables. The player then picks a picture for each variable automatically: lists become rows
            of cells with pointer badges, dictionaries and sets become chips, stacks are drawn as stacks, 2-D lists as grids and
            linked nodes as boxes and arrows. You can edit the input and re-run all three levels yourself.
          </p>
          <p className="mt-3 text-muted">
            "Steps" counts executed Python lines. Work done inside built-ins such as <code className="font-mono text-sm">sorted()</code>{' '}
            counts as one step, so always read the step count together with the time complexity.
          </p>
        </section>
        <section>
          <h2 className="mb-2 text-2xl font-semibold">Original wording</h2>
          <p>
            Every problem statement on this site is written in our own words with our own examples. We list each problem by its
            usual number and title and link to the original page so you can practise and submit there. Code Flow is not
            affiliated with LeetCode. Problems are classic algorithm challenges, explained in our own words.
          </p>
        </section>
        <section>
          <h2 className="mb-2 text-2xl font-semibold">Your data</h2>
          <p>
            There are no accounts and no tracking. Your progress (levels watched, solved problems, bookmarks) is stored only in
            your browser's local storage.
          </p>
        </section>
        <section>
          <h2 className="mb-2 text-2xl font-semibold">Open source</h2>
          <p>The code is MIT licensed. The content pipeline, tracer and visualisers are all in the repository.</p>
        </section>
        <div className="flex flex-wrap gap-3 pt-2">
          <Link to="/" className="btn-solid">Open the roadmap</Link>
          <Link to="/problems" className="btn-ghost">Browse problems</Link>
        </div>
      </div>
    </PageTransition>
  );
}
