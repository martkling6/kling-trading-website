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
  const candidates = route === '/' ? ['dist/index.html'] : [join('dist', route.slice(1).endsWith('.html') ? route.slice(1) : route.slice(1) + '.html'), join('dist', new URL(url).pathname.slice(1).endsWith('.html') ? new URL(url).pathname.slice(1) : new URL(url).pathname.slice(1) + '.html')];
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
for (const url of urls) { const pathname = new URL(url).pathname; if (pathname !== '/' && !pathname.endsWith('.html')) errors.push('Sitemap enthält nicht veröffentlichte Clean-URL: '+url); }
const builtFiles = new Set(urls.map(url => decodeURIComponent(new URL(url).pathname)));
for (const url of urls) { if (url !== origin+'/' && !url.endsWith('.html')) errors.push('Nicht-kanonische Sitemap-URL: '+url); }

const providerFiles = ['bulenox','4proptrader','thetradingpit','nextproptrader','ftmo','the5ers'];
const modelIds = new Set();
const warnings = [];
let modelCount = 0;
for (const provider of providerFiles) {
  const file = 'public/data/' + provider + '-conditions.json';
  if (!existsSync(file)) { errors.push('Anbieterdaten fehlen: ' + file); continue; }
  let data;
  try { data = JSON.parse(readFileSync(file, 'utf8')); }
  catch (error) { errors.push('Ungültiges JSON: ' + file + ': ' + error.message); continue; }
  if (!Array.isArray(data.models) || !data.models.length) {
    errors.push('Keine Kontomodelle: ' + file);
    continue;
  }
  if (!data.updated_at) warnings.push(provider + ': Aktualisierungsdatum fehlt');
  if (!data.affiliate_url) warnings.push(provider + ': Anbieterlink fehlt');
  for (const [index, model] of data.models.entries()) {
    const id = model.id || provider + '[Index ' + index + ']';
    modelCount++;
    if (!model.id) errors.push('Modell-ID fehlt: ' + id);
    if (modelIds.has(model.id)) errors.push('Doppelte Modell-ID: ' + id);
    modelIds.add(model.id);
    if (!Number.isFinite(model.size) || model.size <= 0) errors.push('Ungültige Kontogröße: ' + id);
    if (!Number.isFinite(model.price) || model.price < 0) errors.push('Ungültiger Einstiegspreis: ' + id);
    if (model.activation != null && (!Number.isFinite(model.activation) || model.activation < 0)) errors.push('Ungültige Zusatzgebühr: ' + id);
    if (model.drawdown != null && !['static','end_of_day','intraday_trailing'].includes(model.drawdown)) warnings.push('Unbekanntes Drawdown-Modell: ' + id);
    if (model.payout_cap == null && !model.payout_cap_rule) warnings.push('Auszahlungslimit nicht dokumentiert: ' + id);
    if (!model.payout_conditions) warnings.push('Auszahlungsbedingungen nicht dokumentiert: ' + id);
  }
}
if (warnings.length) console.warn('Datenhinweise (' + warnings.length + '):\\n' + warnings.map(w => ' - ' + w).join('\\n'));
console.log('Anbieterdaten geprüft: ' + providerFiles.length + ' Anbieter, ' + modelCount + ' Kontomodelle.');


// Targeted regression checks for the three GSC-prioritized snippets.
// Validate generated output, not merely the legacy source templates.
const seoSnippetTargets = [
  { path: '4proptrader.html', keyword: '4PropTrader' },
  { path: 'nextproptrader.html', keyword: 'NextPropTrader' },
  { path: 'post/der-trailing-drawdown.html', keyword: 'Trailing Drawdown' }
];
for (const target of seoSnippetTargets) {
  const output = join('dist', target.path);
  if (!existsSync(output)) {
    errors.push('SEO-Snippet-Ziel fehlt im Build: ' + output);
    continue;
  }
  const html = readFileSync(output, 'utf8');
  const title = [...html.matchAll(/<title>([^<]+)<\/title>/gi)];
  const description = [...html.matchAll(/<meta\s+name=["']description["']\s+content=["']([^"']*)["'][^>]*>/gi)];
  const ogTitle = [...html.matchAll(/<meta\s+property=["']og:title["']\s+content=["']([^"']*)["'][^>]*>/gi)];
  const ogDescription = [...html.matchAll(/<meta\s+property=["']og:description["']\s+content=["']([^"']*)["'][^>]*>/gi)];
  const fields = { title, description, ogTitle, ogDescription };
  for (const [field, matches] of Object.entries(fields)) {
    if (matches.length !== 1) errors.push('SEO-Snippet benötigt genau ein ' + field + ': ' + target.path + ' (' + matches.length + ')');
  }
  if (title.length === 1 && (!title[0][1].toLowerCase().includes(target.keyword.toLowerCase()) || title[0][1].length > 95)) {
    errors.push('SEO-Titel unpassend: ' + target.path);
  }
  if (description.length === 1 && (!description[0][1].toLowerCase().includes(target.keyword.toLowerCase()) || description[0][1].length < 70 || description[0][1].length > 190)) {
    errors.push('SEO-Beschreibung unpassend oder unvollständig: ' + target.path);
  }
  if (description.length === 1 && ogDescription.length === 1 && description[0][1] !== ogDescription[0][1]) {
    errors.push('SEO- und OG-Beschreibung widersprechen sich: ' + target.path);
  }
  if (!/<meta\s+name=["']robots["']\s+content=["']index,follow[^"']*["']/i.test(html)) {
    errors.push('SEO-Ziel nicht auf index,follow: ' + target.path);
  }
}

// Focused internal links added after the Search Console landing-page review.
// Guard against broken article-to-guide navigation without auditing the entire site again.
const editorialLinkChecks = [
  ['was-ist-proptrading.html', '/funded-account.html'],
  ['post/der-trailing-drawdown.html', '/prop-trading-drawdown-arten.html'],
  ['post/der-trailing-drawdown.html', '/anbietervergleich2027.html'],
  ['post/topstepx-plattform.html', '/funded-account.html'],
  ['post/topstepx-plattform.html', '/anbietervergleich2027.html'],
  ['nextproptrader.html', '/funded-account.html'],
  ['4proptrader.html', '/prop-trading-drawdown-arten.html']
];
for (const [source, target] of editorialLinkChecks) {
  const builtSource = join('dist', source);
  const builtTarget = join('dist', target.slice(1));
  if (!existsSync(builtSource)) { errors.push('Interner Link: Quellseite fehlt: ' + source); continue; }
  if (!existsSync(builtTarget)) errors.push('Interner Link: Zielseite fehlt: ' + target);
  const html = readFileSync(builtSource, 'utf8');
  if (!html.includes('href="' + target + '"')) errors.push('Interner Link fehlt: ' + source + ' → ' + target);
}

// About-page publishing check: verify one indexable personal page and consistent discovery links.
const aboutFile = 'dist/ueber-mich.html';
if (!existsSync(aboutFile)) {
  errors.push('Über-mich-Seite im Build fehlt');
} else {
  const about = readFileSync(aboutFile, 'utf8');
  const head = about.split('</head>')[0];
  const canon = '<link rel="canonical" href="https://www.kling-trading.de/ueber-mich.html">';
  if (!head.includes(canon)) errors.push('Über-mich Canonical fehlt');
  if (!head.includes('<meta name="robots" content="index,follow,max-image-preview:large">')) errors.push('Über-mich nicht für Indexierung freigegeben');
  if ((about.match(/<h1\b/gi)||[]).length!==1) errors.push('Über-mich benötigt genau eine H1');
  if (!about.includes('Martin Kling') || !about.includes('Affiliate-Links') || !about.includes('Redaktionelle Arbeitsweise')) errors.push('Über-mich Pflichtinhalte fehlen');
  if (!about.includes('href="/anbietervergleich2027.html"')) errors.push('Über-mich Anbietervergleich-Link fehlt');
  if (!head.includes('type="application/ld+json"')) errors.push('Über-mich strukturierte Daten fehlen');
  const data = [...head.matchAll(/<script type="application\/ld\+json">([\s\S]*?)<\/script>/g)];
  if (data.length !== 1) errors.push('Über-mich benötigt genau ein JSON-LD');
  else {
    try {const d=JSON.parse(data[0][1]); if(d['@type']!=='AboutPage'||d.mainEntity?.['@type']!=='Person'||d.mainEntity?.name!=='Martin Kling')errors.push('Über-mich JSON-LD AboutPage/Person unvollständig');}
    catch(e){errors.push('Ungültige Über-mich JSON-LD Daten: '+e.message)}
  }
}
if(!existsSync('dist/about.css')) errors.push('Über-mich Design-CSS im Build fehlt');
if(!sitemap.includes('<loc>https://www.kling-trading.de/ueber-mich.html</loc>')) errors.push('Über-mich Sitemap-Eintrag fehlt');
for(const u of urls){
  const route=decodeURIComponent(new URL(u).pathname);
  const a=route==='/' ? 'dist/index.html' : join('dist',route.slice(1));
  if(!existsSync(a)) continue; // Already covered by the canonical/site audit above
  const html=readFileSync(a,'utf8');
  const head=html.match(/<header\b[\s\S]*?<\/header>/i)?.[0]||'';
  const foot=html.match(/<footer\b[\s\S]*?<\/footer>/i)?.[0]||'';
  if(!head.includes('href="/ueber-mich.html"')) errors.push('Über-mich Navigation fehlt: '+route);
  if(!foot.includes('href="/ueber-mich.html"')) errors.push('Über-mich Footer-Link fehlt: '+route);
}

// Exact, non-duplicative NextPropTrader editorial enhancement.
// Keep the proven search snippet intact while validating source links, graphics, and affiliate disclosures.
const nptBuilt = 'dist/nextproptrader.html';
if (!existsSync(nptBuilt)) errors.push('NextPropTrader HTML-Build fehlt');
else {
  const npt = readFileSync(nptBuilt, 'utf8');
  const essentials = [
    ['Seriositätsabschnitt', 'id="serioesitaet"'],
    ['Payout-Vernetzung', 'href="/prop-trading-auszahlung.html"'],
    ['Konsistenzrechner', 'href="/prop-trading-konsistenzregel.html"'],
    ['Drawdown-Ratgeber', 'href="/prop-trading-drawdown-arten.html"'],
    ['Fairer Review-Hinweis', 'https://de.trustpilot.com/review/nextproptrader.com'],
    ['Aktuelle Funded-Quelle', 'https://nextproptrader.com/en/faq?category=npt-kb-funded'],
    ['Trading-Regeln-Quelle', 'https://nextproptrader.com/de/faq?category=npt-kb-trading'],
    ['Payout-Regeln-Quelle', 'https://nextproptrader.com/de/faq?category=npt-kb-payouts'],
    ['Korrekte Funded-Gebühr', '95 €'],
    ['Manuelle 30-Tage-Zahlung', 'manuell']
  ];
  for (const [label, token] of essentials) if (!npt.includes(token)) errors.push('NextPropTrader '+label+' fehlt');
  if (npt.includes('95  (' + errors.length + '):\n' + errors.map(e => ' - ' + e).join('\n'));
  process.exitCode = 1;
} else {
  console.log('SEO-/Build-Prüfung erfolgreich: ' + urls.length + ' Sitemap-Seiten, Canonicals und Open-Graph-URLs geprüft.');
}
)) errors.push('NextPropTrader hat noch veraltete 95-Dollar-Preisangabe');
  if ((npt.match(/<figure class="npt-explainer">/g)||[]).length!==2) errors.push('NextPropTrader: zwei integrierte Diagramme fehlen');
  if ((npt.match(/class="npt-mobile-illustration"/g)||[]).length!==2) errors.push('NextPropTrader: mobile Grafik-Alternativen fehlen');
  if (!npt.includes('aria-labelledby="npt-trust-title npt-trust-desc"') || !npt.includes('aria-labelledby="npt-cons-title npt-cons-desc"')) errors.push('NextPropTrader: SVG-Bildbeschreibungen fehlen');
  const referralLinks=[...npt.matchAll(/<a\b[^>]*>/g)].filter(m=>m[0].includes('href="https://nextproptrader.com/partner/kling"'));
  if (referralLinks.length<4) errors.push('NextPropTrader: Affiliate-Verlinkungen fehlen');
  for(const [i,l] of referralLinks.entries()) if (!/rel="[^"]*sponsored[^"]*nofollow[^"]*"/.test(l[0])) errors.push('NextPropTrader: Partnerlink '+i+' nicht als Werbung gekennzeichnet');
}

if (errors.length) {
  console.error('SEO-/Build-Prüfung fehlgeschlagen (' + errors.length + '):\n' + errors.map(e => ' - ' + e).join('\n'));
  process.exitCode = 1;
} else {
  console.log('SEO-/Build-Prüfung erfolgreich: ' + urls.length + ' Sitemap-Seiten, Canonicals und Open-Graph-URLs geprüft.');
}
