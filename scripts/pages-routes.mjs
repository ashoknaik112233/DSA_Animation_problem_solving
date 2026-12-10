/**
 * GitHub Pages has no SPA fallback. After `vite build`, give every page in the
 * sitemap its own copy of index.html (dist/problem/two-sum/index.html, …) so
 * those addresses load with a normal 200 status and can be indexed. Anything
 * else still reaches the app through 404.html.
 *
 *   node scripts/pages-routes.mjs dist https://owner.github.io/repo
 */
import { copyFile, mkdir, readFile } from 'node:fs/promises';
import { join } from 'node:path';

const [dist = 'dist', siteUrl = ''] = process.argv.slice(2);
const site = siteUrl.replace(/\/$/, '');
const sitemap = await readFile(join(dist, 'sitemap.xml'), 'utf8');
const index = join(dist, 'index.html');

let written = 0;
for (const [, loc] of sitemap.matchAll(/<loc>([^<]+)<\/loc>/g)) {
  if (!loc.startsWith(site)) continue;
  const route = decodeURIComponent(loc.slice(site.length)).replace(/^\/+|\/+$/g, '');
  // Only plain route segments: never write outside dist.
  if (!route || !/^[a-z0-9/_-]+$/i.test(route) || route.split('/').includes('..')) continue;
  await mkdir(join(dist, route), { recursive: true });
  await copyFile(index, join(dist, route, 'index.html'));
  written++;
}
await copyFile(index, join(dist, '404.html'));
console.log(`pages-routes: wrote ${written} route pages and 404.html`);
