import { readFileSync, existsSync } from 'node:fs';
import { join } from 'node:path';

const origin = 'https://www.kling-trading.de';
const sitemap = readFileSync('public/sitemap.xml', 'utf8');
const urls = [...sitemap.matchAll(/<loc>([^<]+)<\/loc>/g)].map(match => match[1]);
const errors = [];
const seen = new Set();

for (const url of urls) {
  if (seen.has(url)) errors.push('Doppelte Sitemap-URL: ' + url);
  seen.add(url);
  if (!url.startsWith(origin + '/')) {
    errors.push('Fremde oder ungültige Sitemap-URL: ' + url);
    continue;
  }
  const route = decodeURIComponent(new URL(url).pathname);
  const candidates = route === '/' ? ['dist/index.html'] : [join('dist', route.slice(1) + '.html'), join('dist', new URL(url).pathname.slice(1) + '.html')];
  const output = candidates.find(existsSync) || candidates[0];
  if (!existsSync(output)) {
    errors.push('Seite fehlt im Build: ' + url + ' (' + output + ')');
    continue;
  }
  const html = readFileSync(output, 'utf8');
  const canonical = html.match(/<link\s+rel=["']canonical["'][^>]*href=["']([^"']+)["']/i)?.[1];
  const ogUrl = html.match(/<meta\s+property=["']og:url["'][^>]*content=["']([^"']+)["']/i)?.[1];
  if (canonical !== url) errors.push('Canonical weicht ab: ' + url + ' → ' + (canonical || 'fehlt'));
  if (ogUrl !== url) errors.push('og:url weicht ab: ' + url + ' → ' + (ogUrl || 'fehlt'));
  if (!/<title>[^<]+<\/title>/i.test(html)) errors.push('Seitentitel fehlt: ' + url);
}
if (!urls.length) errors.push('Sitemap enthält keine URLs.');
if (errors.length) {
  console.error('SEO-/Build-Prüfung fehlgeschlagen (' + errors.length + '):\n' + errors.map(e => ' - ' + e).join('\n'));
  process.exitCode = 1;
} else {
  console.log('SEO-/Build-Prüfung erfolgreich: ' + urls.length + ' Sitemap-Seiten, Canonicals und Open-Graph-URLs geprüft.');
}
