import { readFileSync, existsSync } from 'node:fs';
import { join } from 'node:path';
import { createHash } from 'node:crypto';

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
// Sitemap and canonical signals must agree for known migration aliases.
const seoAliases = {
  'post/einführung-in-0dte-optionen.html': 'post-einfuehrung-in-0dte-optionen.html',
  'post-einf%C3%BChrung-in-0dte-optionen.html': 'post-einfuehrung-in-0dte-optionen.html',
  'post/topstepx-plattform.html': 'post-topstepx-plattform.html',
  'post/der-trailing-drawdown.html': 'post-der-trailing-drawdown.html',
  'post/prop-trading-steuern.html': 'post-prop-trading-steuern.html',
  'post/so-meisterst-du-die-neuen-trading-regeln-mit-the-trading-pit.html': 'post-so-meisterst-du-die-neuen-trading-regeln-mit-the-trading-pit.html',
  'the5ers.html': 'th5ers.html'
};
for (const [alias, target] of Object.entries(seoAliases)) {
  const preferred = origin + '/' + target;
  if (urls.some(url => decodeURIComponent(new URL(url).pathname) === '/' + alias)) errors.push('Alias in Sitemap: ' + alias);
  if (!urls.includes(preferred)) errors.push('Kanonisches Ziel fehlt in Sitemap: ' + preferred);
  const filename = join('dist', alias);
  if (!existsSync(filename)) {
    errors.push('Historische Alias-Route fehlt im Build: ' + alias);
    continue;
  }
  const html = readFileSync(filename, 'utf8');
  if (!html.includes('<link rel="canonical" href="' + preferred + '">')) errors.push('Alias-Canonical weicht ab: ' + alias);
  if (!html.includes('<meta property="og:url" content="' + preferred + '">')) errors.push('Alias og:url weicht ab: ' + alias);
}
if (!urls.length) errors.push('Sitemap enthält keine URLs.');
for (const url of urls) { const pathname = new URL(url).pathname; if (pathname !== '/' && !pathname.endsWith('.html')) errors.push('Sitemap enthält nicht veröffentlichte Clean-URL: '+url); }
const builtFiles = new Set(urls.map(url => decodeURIComponent(new URL(url).pathname)));
for (const url of urls) { if (url !== origin+'/' && !url.endsWith('.html')) errors.push('Nicht-kanonische Sitemap-URL: '+url); }

const providerFiles = ['bulenox','4proptrader','thetradingpit','nextproptrader','ftmo','the5ers','myfundedfutures'];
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
    if (!(model.price === null && model.price_status === 'not_verified' && model.price_reference) && (!Number.isFinite(model.price) || model.price < 0)) errors.push('Ungültiger Einstiegspreis: ' + id);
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

// Targeted NextPropTrader publishing regression checks.
const nptBuilt = 'dist/nextproptrader.html';
if (!existsSync(nptBuilt)) errors.push('NextPropTrader HTML-Build fehlt');
else {
  const npt = readFileSync(nptBuilt, 'utf8');
  const required = [
    ['Seriosität', 'id="serioesitaet"'],
    ['Auszahlungsratgeber', 'href="/prop-trading-auszahlung.html"'],
    ['Konsistenzrechner', 'href="/prop-trading-konsistenzregel.html"'],
    ['Drawdown-Ratgeber', 'href="/prop-trading-drawdown-arten.html"'],
    ['Öffentliche Bewertungen', 'https://de.trustpilot.com/review/nextproptrader.com'],
    ['Funded-FAQ', 'https://nextproptrader.com/en/faq?category=npt-kb-funded'],
    ['Trading-FAQ', 'https://nextproptrader.com/de/faq?category=npt-kb-trading'],
    ['Payout-FAQ', 'https://nextproptrader.com/de/faq?category=npt-kb-payouts'],
    ['Aktuelle Funded-Gebühr', '95 €'],
    ['Manuelle Zahlung', 'manuell']
  ];
  for (const [label, token] of required) if (!npt.includes(token)) errors.push('NextPropTrader '+label+' fehlt');
  if (npt.split('<figure class="npt-explainer">').length!==3) errors.push('NextPropTrader: zwei integrierte Diagramme fehlen');
  if (npt.split('class="npt-mobile-illustration"').length!==3) errors.push('NextPropTrader: mobile Grafik-Alternativen fehlen');
  if (!npt.includes('aria-labelledby="npt-trust-title npt-trust-desc"') || !npt.includes('aria-labelledby="npt-cons-title npt-cons-desc"')) errors.push('NextPropTrader: SVG-Bildbeschreibungen fehlen');
  const partnerLinkCount = npt.split('href="https://nextproptrader.com/partner/kling"').length-1;
  const disclosureCount = npt.split('rel="sponsored nofollow noopener noreferrer"').length-1;
  if (partnerLinkCount<4 || disclosureCount<partnerLinkCount) errors.push('NextPropTrader: Affiliate-Verlinkungen fehlen oder Werbung nicht gekennzeichnet');
}


// Targeted 4PropTrader editorial regression without changing the existing SEO snippet.
const fourBuilt = 'dist/4proptrader.html';
if (!existsSync(fourBuilt)) errors.push('4PropTrader HTML-Build fehlt');
else {
  const four = readFileSync(fourBuilt,'utf8');
  const required = [
    ['Erfahrungen und Regeln', 'id="erfahrungen-und-regeln"'],
    ['Quellendokumentierter Risiko-Abschnitt', '4PropTrader Erfahrungen: Welche Regeln sind wirklich wichtig?'],
    ['Futures-FAQ', 'https://4proptrader.com/en/faq/futures'],
    ['Terms', 'https://4proptrader.com/en/terms'],
    ['Konsistenzrechner', 'href="/prop-trading-konsistenzregel.html"'],
    ['Auszahlungsratgeber', 'href="/prop-trading-auszahlung.html"'],
    ['Drawdown-Ratgeber', 'href="/prop-trading-drawdown-arten.html"'],
    ['Check-Grafik', 'id="fourCheckTitle"'],
    ['Mobiles Grafik-Layout', 'class="four-mobile"']
  ];
  for (const [label, token] of required) if(!four.includes(token)) errors.push('4PropTrader '+label+' fehlt');
  if (four.split('<h1').length!==2) errors.push('4PropTrader braucht genau eine H1');
  if (four.includes('<p><div class="table-scroll">')) errors.push('4PropTrader hat verschachteltes p/div in der Auszahlungstabelle');
  const links = four.split('href="https://4proptrader.com/?referrer=martin-6394"').length-1;
  const disclosure = four.split('rel="sponsored nofollow noopener noreferrer"').length-1;
  if (links<4 || disclosure < links) errors.push('4PropTrader: bisherige Affiliate-Links fehlen oder sind nicht gekennzeichnet');
}
if(!readFileSync('dist/prop-trading-drawdown-arten.html','utf8').includes('href="/4proptrader.html#erfahrungen-und-regeln"')) errors.push('4PropTrader Kontextlink aus dem EOD-Ratgeber fehlt');

// MFFU publication and conditions safeguards.
const mffOutput = 'dist/myfundedfutures.html';
if (!existsSync(mffOutput)) errors.push('MFFU-Profil fehlt im Build');
else {
  const page=readFileSync(mffOutput,'utf8');
  if ((page.match(/<h1\b/gi)||[]).length!==1 || !page.includes('content="index,follow,max-image-preview:large"')) errors.push('MFFU H1 oder Indexierungsfreigabe fehlt');
  const links=[...page.matchAll(/<a\b[^>]*href="https:\/\/myfundedfutures\.com\/challenge\?ref=15601"[^>]*>/g)];
  if (links.length<4 || links.some(l=>!l[0].includes('rel="sponsored nofollow noopener noreferrer"'))) errors.push('MFFU Partnerlink fehlt oder ist nicht als Werbung gekennzeichnet');
}
for (const path of ['dist/index.html','dist/anbieter.html','dist/anbietervergleich2027.html']) {
  if (!readFileSync(path,'utf8').includes('href="/myfundedfutures.html"')) errors.push('MFFU interner Link fehlt: '+path);
}
if (!sitemap.includes('<loc>https://www.kling-trading.de/myfundedfutures.html</loc>')) errors.push('MFFU Sitemap-Eintrag fehlt');
const mffJson=readFileSync('public/data/myfundedfutures-conditions.json','utf8');
if (mffJson!==readFileSync('src/data/myfundedfutures-conditions.json','utf8')) errors.push('MFFU interne/öffentliche Daten weichen ab');
const mffData=JSON.parse(mffJson);
const mffCheckout = {
  builder: {25000:52.5,50000:76.5,100000:141,150000:199},
  rapid: {25000:72.5,50000:104.5,100000:178,150000:231.5},
  rapid_eod: {25000:72.5,50000:137.5},
  pro: {50000:132.5,100000:200.5,150000:278.5}
};
if (mffData.models.length!==16 || new Set(mffData.models.map(m=>m.id)).size!==16 || mffData.models.filter(m=>m.family==='mff_signature').length!==3) errors.push('MFFU Modellbestand unvollständig');
for (const [plan, prices] of Object.entries(mffCheckout)) {
  for (const [size, price] of Object.entries(prices)) {
    const model = mffData.models.find(m=>m.family==='mff_'+plan && m.size===Number(size));
    if (model?.price!==price || model.regular_price!==price*2 || model.activation!==0 || model.billing_period!=='one_time_evaluation' || model.price_status!=='checkout_offer_snapshot') errors.push('MFFU Checkout prüfen: '+plan+' '+size);
  }
}
if (mffData.affiliate_url!=='https://myfundedfutures.com/challenge?ref=15601'||mffData.partner_code!=='KLING'||mffData.offers.length!==0) errors.push('MFFU Partnerdaten oder nicht verifizierte Rabatte fehlerhaft');
if (!readFileSync('dist/anbietervergleich2027.html','utf8').includes('/data/myfundedfutures-conditions.json')) errors.push('MFFU Vergleichsdaten nicht eingebunden');

// NXT Christmas promotion: exact official partner-page prices, source distinction and expiry.
const nptDataText=readFileSync('public/data/nextproptrader-conditions.json','utf8');
if (nptDataText!==readFileSync('src/data/nextproptrader-conditions.json','utf8')) errors.push('NXT interne/öffentliche Daten weichen ab');
const nptData=JSON.parse(nptDataText);
const nptPromo=nptData.offers.find(o=>o.id==='npt-christmas-2026-12-18');
const nptPrices={10000:38.15,25000:48.65,50000:59.15,100000:83.65,150000:104.65,250000:174.65};
if (nptPromo?.percent!==65 || nptPromo.code!==null || nptPromo.expires_at!=='2026-12-26T18:00:00Z' || nptPromo.checkout_verified_sizes?.join(',')!=='50000,100000') errors.push('NXT Aktionsdaten, Ablauf oder Checkout-Nachweis stimmen nicht');
for (const [size,price] of Object.entries(nptPrices)) {
  if (nptPromo?.verified_model_prices_eur?.[size]!==price || !nptPromo.website_verified_sizes?.includes(Number(size))) errors.push('NXT Aktionspreis fehlt: '+size);
  if (!readFileSync(nptBuilt,'utf8').includes('data-npt-size="'+size+'"')) errors.push('NXT Aktionspreis im Profil fehlt: '+size);
}
if (!readFileSync('dist/anbietervergleich2027.html','utf8').includes('nptCheckout')) errors.push('NXT Preisquellen-Unterscheidung fehlt');

// VAT notice: both result cards and direct comparison, without modifying numeric prices.
const vatComparison = readFileSync('dist/anbietervergleich2027.html','utf8');
const vatNotice = '* Je nach Anbieter und Wohnsitz kann zusätzlich Mehrwertsteuer anfallen. Maßgeblich ist der Endpreis im Checkout.';
if (!vatComparison.includes('id="kt-vat-note" class="kt-vat-note"') || vatComparison.split(vatNotice).length !== 3 || !vatComparison.includes('class="kt-vat-mark"') || !vatComparison.includes('feeMoney')) errors.push('Mehrwertsteuer-Hinweis oder Preissternchen fehlt');

// Every fetched conditions JSON is content-versioned, matching the exact deployed bytes.
for (const name of ['4proptrader', 'nextproptrader', 'anbietervergleich2027']) {
  const built = readFileSync('dist/' + name + '.html', 'utf8');
  const source = readFileSync('src/legacy/' + name + '.html', 'utf8');
  for (const [path] of source.matchAll(/\/data\/[a-z0-9-]+-conditions\.json/g)) {
    const version = createHash('sha256').update(readFileSync('dist' + path)).digest('hex').slice(0, 16);
    if (!built.includes(path + '?v=' + version) || new RegExp(path.replace('.', '\\.') + '["\']').test(built)) errors.push('Konditionsdaten ohne passenden Cache-Fingerprint: ' + name + ' ' + path);
  }
}
if (errors.length) {
  console.error('SEO-/Build-Prüfung fehlgeschlagen (' + errors.length + '):\n' + errors.map(e => ' - ' + e).join('\n'));
  process.exitCode = 1;
} else {
  console.log('SEO-/Build-Prüfung erfolgreich: ' + urls.length + ' Sitemap-Seiten, Canonicals und Open-Graph-URLs geprüft.');
}
