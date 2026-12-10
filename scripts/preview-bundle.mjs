// Finishes the self-contained preview build (a single-folder copy of the site
// that runs inside a sandboxed frame): relative icon links, one packed JSON file per problem, Google Fonts in
// place of bundled font files, and a search description.
import { existsSync, readdirSync, readFileSync, rmSync, writeFileSync } from 'node:fs';
import { join } from 'node:path';

const indexPath = join('dist-preview', 'index.html');
let html = readFileSync(indexPath, 'utf8');
html = html.replace('href="/favicon.svg"', 'href="./favicon.svg"').replace('content="/og.png"', 'content="./og.png"');
if (!html.includes('fonts.googleapis.com')) {
  html = html.replace(
    '</head>',
    '    <link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=JetBrains+Mono:wght@400;600&family=Space+Grotesk:wght@400;500;600;700&display=swap" />\n  </head>',
  );
}
if (!html.includes('claude:search')) {
  html = html.replace(
    '</title>',
    '</title>\n    <meta name="claude:search" content="Code Flow, an animated algorithm practice site. Browse a roadmap of classic coding interview problems, read original explanations, and watch brute, better and optimal Python solutions run step by step with arrays, pointers, hash maps and stacks drawn live. Dark and light themes." />',
  );
}
writeFileSync(indexPath, html);
// Each problem's files are packed into one JSON file (data/problems/<slug>.json),
// so the preview uploads ~150 files instead of ~900.
const problems = join('dist-preview', 'data', 'problems');
for (const slug of readdirSync(problems)) {
  const dir = join(problems, slug);
  const read = (f) => readFileSync(join(dir, f), 'utf8');
  const notesFile = join(dir, 'notes.json');
  const packed = {
    meta: JSON.parse(read('meta.json')),
    question: read('question.md'),
    answer: read('answer.md'),
    code: { brute: read('brute.py'), better: read('better.py'), optimal: read('optimal.py') },
    notes: existsSync(notesFile) ? JSON.parse(read('notes.json')) : {},
  };
  writeFileSync(join(problems, `${slug}.json`), JSON.stringify(packed));
  rmSync(dir, { recursive: true });
}
console.log('preview bundle ready in dist-preview');
