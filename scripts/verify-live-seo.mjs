// Read-only live verification of the SEO snippets deployed through Wix.
// This script never modifies the website or requests indexing.
// A failed check is diagnostic evidence; it does not trigger a rollback or deployment.
const baseUrl = 'https://www.kling-trading.de';
const targets = [
  {
    path: '/4proptrader.html',
    title: '4PropTrader Erfahrungen: Regeln & Kosten | Kling Trading',
    description: '4PropTrader im Überblick: Futures- und CFD-Challenges, Preise, EOD-Drawdown und Auszahlungsregeln. Chancen und Nachteile verständlich erklärt.'
  },
  {
    path: '/nextproptrader.html',
    title: 'NextPropTrader seriös? Erfahrungen & Auszahlungen | Kling Trading',
    description: 'Wie seriös ist NextPropTrader? Wir erklären Challenge-Kosten, Drawdown, Funded-Gebühren, Auszahlungen und wichtige Regeln – mit Chancen und Risiken.'
  },
  {
    path: '/post/der-trailing-drawdown.html',
    title: 'Trailing Drawdown erklärt: EOD vs. Intraday | Kling Trading',
    description: 'Trailing Drawdown im Prop Trading verstehen: So unterscheiden sich Intraday- und End-of-Day-(EOD)-Drawdown. Mit Beispielen zur nachlaufenden Verlustgrenze.'
  }
];

const unescapeHtml = text => text
  .replace(/&amp;/gi, '&')
  .replace(/&quot;/gi, '"')
  .replace(/&#39;|&apos;/gi, "'")
  .replace(/&lt;/gi, '<')
  .replace(/&gt;/gi, '>');

function getTitle(html) {
  return unescapeHtml(html.match(/<title[^>]*>([\s\S]*?)<\/title>/i)?.[1]?.trim() ?? '');
}

function getMeta(html, attrName, attrValue) {
  const tags = html.match(/<meta\b[^>]*>/gi) ?? [];
  for (const tag of tags) {
    const attrs = Object.fromEntries([...tag.matchAll(/([\w:-]+)\s*=\s*["']([^"']*)["']/g)]
      .map(([, key, value]) => [key.toLowerCase(), unescapeHtml(value)]));
    if (attrs[attrName] === attrValue) return attrs.content ?? '';
  }
  return '';
}

let failed = false;
for (const item of targets) {
  const url = baseUrl + item.path;
  try {
    const response = await fetch(url, {
      redirect: 'follow',
      signal: AbortSignal.timeout(20000),
      headers: { 'User-Agent': 'KlingTrading-Live-SEO-Verification/1.0' }
    });
    const html = await response.text();
    const actualTitle = getTitle(html);
    const actualDescription = getMeta(html, 'name', 'description');
    const actualOgTitle = getMeta(html, 'property', 'og:title');
    const actualOgDescription = getMeta(html, 'property', 'og:description');
    const expectedOgTitle = item.title.replace(/ \| Kling Trading$/, '');
    const checks = {
      httpOk: response.ok,
      title: actualTitle === item.title,
      description: actualDescription === item.description,
      ogTitle: actualOgTitle === expectedOgTitle,
      ogDescription: actualOgDescription === item.description
    };
    const passed = Object.values(checks).every(Boolean);
    console.log(JSON.stringify({
      requestedUrl: url,
      responseUrl: response.url,
      status: response.status,
      result: passed ? 'PASS' : 'FAIL',
      checks,
      actualTitle,
      actualDescription,
      actualOgTitle,
      actualOgDescription
    }, null, 2));
    if (!passed) failed = true;
  } catch (error) {
    failed = true;
    console.error(JSON.stringify({ url, result: 'ERROR', error: String(error) }));
  }
}
// Read-only check of user-deployed NextPropTrader editorial content after the Wix release.
const nptLive = [
  ['/nextproptrader.html', [
    ['Seriositätsanalyse', 'id="serioesitaet"'],
    ['Original-Trust-Grafik', 'id="npt-trust-title"'],
    ['Original-Consistency-Grafik', 'id="npt-cons-title"'],
    ['Grafiken auf Mobilgeräten', 'class="npt-mobile-illustration"'],
    ['Auszahlungsratgeber verknüpft', 'href="/prop-trading-auszahlung.html"'],
    ['Konsistenzrechner verknüpft', 'href="/prop-trading-konsistenzregel.html"'],
    ['Aktuelle Funded-Gebühr', '95 €'],
    ['Affiliate-Link', 'href="https://nextproptrader.com/partner/kling"'],
    ['Affiliate-Attribut', 'rel="sponsored nofollow noopener noreferrer"']
  ]],
  ['/funded-account.html', [
    ['Kontextlink zur NextPropTrader-Bewertung', 'href="/nextproptrader.html#serioesitaet"']
  ]]
];
for (const [path, checks] of nptLive) {
  try {
    const url = baseUrl + path;
    const response = await fetch(url, {
      redirect: 'follow',
      signal: AbortSignal.timeout(20000),
      headers: { 'User-Agent': 'KlingTrading-Live-SEO-Verification/1.0' }
    });
    const body = await response.text();
    const results = Object.fromEntries(checks.map(([label, needle]) => [label, body.includes(needle)]));
    const passed = response.ok && Object.values(results).every(Boolean);
    console.log(JSON.stringify({ url, status: response.status, result: passed ? 'PASS' : 'FAIL', checks: results }, null, 2));
    if (!passed) failed = true;
  } catch (error) {
    failed = true;
    console.error(JSON.stringify({url:baseUrl+path, result:'ERROR', error:String(error)}));
  }
}

// Read-only live verification of the user-deployed 4PropTrader expansion.
// Check the published HTML, not just the GitHub source. No click events are sent.
const fourLive = [
  ['/4proptrader.html', [
    ['Neuer Regel- und Erfahrungsabschnitt', 'id="erfahrungen-und-regeln"'],
    ['Eigene Grafik', 'id="fourCheckTitle"'],
    ['Mobile Grafik', 'class="four-mobile"'],
    ['40-Prozent-Regel', '40-%'],
    ['Bestehender Auszahlungsratgeber', 'href="/prop-trading-auszahlung.html"'],
    ['Bestehender Konsistenzrechner', 'href="/prop-trading-konsistenzregel.html"'],
    ['Bestehender Drawdown-Ratgeber', 'href="/prop-trading-drawdown-arten.html"'],
    ['Affiliate-Ziel vorhanden', 'href="https://4proptrader.com/?referrer=martin-6394"'],
    ['Affiliate-Link gekennzeichnet', 'rel="sponsored nofollow noopener noreferrer"']
  ]],
  ['/prop-trading-drawdown-arten.html', [
    ['Rücklink zur 4PropTrader-Vertiefung', 'href="/4proptrader.html#erfahrungen-und-regeln"']
  ]]
];
for (const [path, checks] of fourLive) {
  const url = baseUrl + path;
  try {
    const response = await fetch(url, {
      redirect: 'follow',
      signal: AbortSignal.timeout(20000),
      headers: { 'User-Agent': 'KlingTrading-Live-SEO-Verification/1.0' }
    });
    const body = await response.text();
    const results = Object.fromEntries(checks.map(([label, needle]) => [label, body.includes(needle)]));
    const passed = response.ok && Object.values(results).every(Boolean);
    console.log(JSON.stringify({ url, status: response.status, result: passed ? 'PASS' : 'FAIL', checks: results }, null, 2));
    if (!passed) failed = true;
  } catch (error) {
    failed = true;
    console.error(JSON.stringify({ url, result:'ERROR', error:String(error) }));
  }
}

if (failed) {
  console.error('Live SEO verification failed: at least one Wix response differs from the tested code.');
  process.exitCode = 1;
} else {
  console.log('Live SEO verification passed: all three pages serve the expected metadata.');
}
