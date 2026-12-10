// Finishes the self-contained preview build (a single-folder copy of the site
// that runs inside a sandboxed frame): relative icon links, .py.txt solutions, Google Fonts in
// place of bundled font files, and a search description.
import { readdirSync, readFileSync, renameSync, writeFileSync } from 'node:fs';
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
// Solutions ship as .py.txt: some static hosts refuse the .py type.
const problems = join('dist-preview', 'data', 'problems');
for (const slug of readdirSync(problems)) {
  for (const f of readdirSync(join(problems, slug))) {
    if (f.endsWith('.py')) renameSync(join(problems, slug, f), join(problems, slug, `${f}.txt`));
  }
}
console.log('preview bundle ready in dist-preview');
