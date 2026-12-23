import { readFileSync, existsSync } from 'node:fs';

const published = 'funded-account.html';
const planned = [
  { path: 'content/blog-drafts/prop-trading-ohne-challenge.html', url: 'prop-trading-ohne-challenge.html' },
  { path: 'content/blog-drafts/futures-prop-firm.html', url: 'futures-prop-firm.html' }
];
const sitemap = readFileSync('public/sitemap.xml', 'utf8');
const errors = [];

function requireOnce(content, regex, label) {
  const count = [...content.matchAll(regex)].length;
  if (count !== 1) errors.push(label + ' expected once; observed ' + count);
}
function getMeta(content, kind, value) {
  for (const m of content.matchAll(/<meta\b[^>]*>/gi)) {
    const attrs = Object.fromEntries([...m[0].matchAll(/([\w:-]+)=["']([^"']*)["']/g)].map(([,k,v])=>[k,v]));
    if(attrs[kind]===value) return attrs.content;
  }
  return null;
}
const file = 'dist/' + published;
if (!existsSync(file)) errors.push('Published article missing from dist: ' + published);
else {
  const html = readFileSync(file, 'utf8');
  const head = html.split('</head>')[0]; // SVG diagrams also contain accessible <title> elements.
  requireOnce(html, /<h1\b[^>]*>/gi, 'Funded article H1');
  requireOnce(head, /<title\b[^>]*>/gi, 'Funded article title');
  requireOnce(html, /<meta\s+name=["']description["']/gi, 'Funded article meta description');
  requireOnce(html, /<script\s+type=["']application\/ld\+json["']/gi, 'Funded article Article JSON-LD');
  if (!html.includes('<meta name="robots" content="index,follow')) errors.push('Funded article not indexable');
  if (!html.includes('https://www.kling-trading.de/funded-account.html')) errors.push('Funded article canonical missing');
  if ((html.match(/<svg\b/g) || []).length < 2) errors.push('Funded article must have two original SVG diagrams');
  if (!/<a[^>]*href=["']\/anbietervergleich2027.html["']/i.test(html)) errors.push('Contextual link to provider comparison missing');
  if (!/<a[^>]*href=["']\/prop-trading-drawdown-arten.html["']/i.test(html)) errors.push('Contextual link to drawdown guide missing');
  if (!/<a[^>]*href=["']\/prop-trading-auszahlung.html["']/i.test(html)) errors.push('Contextual link to payout guide missing');
  if (!/<article\b/i.test(html)) errors.push('No semantic article element in published guide');
  if (!/<link rel="stylesheet" href="\/blog-features.css"/i.test(html)) errors.push('Editorial CSS link missing');
  if (getMeta(html,'property','og:type') !== 'article') errors.push('og:type must be article');
  const chunks=[...html.matchAll(/<script\s+type=["']application\/ld\+json["']\s*>([\s\S]*?)<\/script>/gi)];
  for(const chunk of chunks) {
    try {
      const obj=JSON.parse(chunk[1]);
      if(obj['@type'] !== 'Article' || obj.datePublished !== '2026-12-16') errors.push('Article schema missing / unexpected publish date');
    }catch(error){errors.push('Invalid article JSON-LD: '+error.message)}
  }
}
if(!sitemap.includes('<loc>https://www.kling-trading.de/funded-account.html</loc>')) errors.push('Funded article missing from sitemap');
const blog = readFileSync('src/legacy/blog.html','utf8');
const wissen = readFileSync('src/legacy/wissen.html','utf8');
if (!blog.includes('href="/funded-account.html"')) errors.push('Blog listing missing published article');
if (!wissen.includes('href="/funded-account.html"')) errors.push('Knowledge page missing published article');
if (!existsSync('dist/blog-features.css')) errors.push('Blog illustration CSS missing from build');
for (const draft of planned) {
  if(!existsSync(draft.path)) errors.push('Expected future draft missing: '+draft.path);
  else {
    const html = readFileSync(draft.path,'utf8');
    if (!html.includes('<meta name="robots" content="noindex')) errors.push('Draft robots flag missing: '+draft.path);
    if ((html.match(/<svg\b/g)||[]).length < 2) errors.push('Draft original SVG diagrams missing: '+draft.path);
    if(!html.includes('href="/funded-account.html"')) errors.push('Draft missing relationship to published guide: '+draft.path);
    if (draft.url === 'futures-prop-firm.html') {
      const expected = [
        ['Gegenüberstellung der Futures-Anbieter','id="praxisvergleich"'],
        ['NextPropTrader-Kontextlink','href="/nextproptrader.html#serioesitaet"'],
        ['4PropTrader-Kontextlink','href="/4proptrader.html#erfahrungen-und-regeln"'],
        ['CME-Quelle','https://www.cmegroup.com/articles/faqs/micro-e-mini-equity-index-futures-frequently-asked-questions.html'],
        ['NextPropTrader Originalquelle','https://nextproptrader.com/de/faq?category=npt-kb-evaluation'],
        ['4PropTrader Originalquelle','https://4proptrader.com/de/futures/evaluation-rules-parameters'],
        ['Zum Anbieter-Vergleich','href="/anbietervergleich2027.html"'],
        ['Zugang zur Über-mich-Seite','href="/ueber-mich.html"']
      ];
      for (const [label, token] of expected) if(!html.includes(token)) errors.push('Futures-Entwurf: '+label+' fehlt');
      if ((html.match(/<h1\b/gi)||[]).length!==1) errors.push('Futures-Entwurf: genau eine H1 erwartet');
      if ((html.match(/<svg\b/gi)||[]).length!==2) errors.push('Futures-Entwurf: genau zwei originale Grafiken erwartet');
      if (!html.includes('Redaktioneller Entwurf') || !html.includes('Veröffentlichung folgt')) errors.push('Futures-Entwurf: Entwurfsstatus wurde vor Freigabe entfernt');
    }
  }
  if(sitemap.includes('/'+draft.url+'</loc>')) errors.push('Unpublished draft in sitemap: '+draft.url);
  if(existsSync('dist/'+draft.url)) errors.push('Unpublished draft accidentally included in dist: '+draft.url);
  if(blog.includes('href="/'+draft.url+'"') || wissen.includes('href="/'+draft.url+'"')) errors.push('Unpublished article accidentally linked: '+draft.url);
}
// News-Trading editorial article: protect sources, contextual entry points and accessible artwork.
const newsSlug='news-trading-prop-trading.html',newsFile='dist/'+newsSlug;
if(!existsSync(newsFile)) errors.push('News-Trading article missing');
else {
  const news=readFileSync(newsFile,'utf8'),head=news.split('</head>')[0];
  requireOnce(news, /<h1\b[^>]*>/gi, 'News-Trading H1');
  requireOnce(head, /<title\b[^>]*>/gi, 'News-Trading title');
  requireOnce(head, /<meta\s+name=["']description["']/gi, 'News-Trading description');
  if((news.match(/<svg\b/g)||[]).length!==3) errors.push('News article: 3 original visuals required');
  if(!news.includes('<article class="ed-main">')) errors.push('News: missing article element');
  if(getMeta(news,'property','og:type')!=='article') errors.push('News: og:type invalid');
  for(const href of ['/', '/wirtschaftskalender.html','/boersenzeiten.html','/anbietervergleich2027.html','/ftmo.html','/th5ers.html','/myfundedfutures.html']) if(!news.includes('href="'+href+'"')) errors.push('News link missing: '+href);
  for(const url of ['https://ftmo.com/de/faq/darf-ich-news-traden/','https://www.the5ers.com/faqs/is-news-trading-allowed-in-the-high-stakes-program2024/','https://help.myfundedfutures.com/en/articles/8230009-news-trading-policy']) if(!news.includes(url)) errors.push('News official reference missing: '+url);
  const json=news.match(/<script\s+type=["']application\/ld\+json["']>([\s\S]*?)<\/script>/i);
  try{const item=JSON.parse(json?.[1]||'');if(item['@type']!=='Article'||item.datePublished!=='2026-12-23'||item.mainEntityOfPage!=='https://www.kling-trading.de/'+newsSlug)errors.push('News: article schema invalid')}catch(e){errors.push('News: invalid JSON-LD')}
}
for(const [label,filename] of [['Blog','src/legacy/blog.html'],['Wissen','src/legacy/wissen.html'],['Kalender','src/legacy/wirtschaftskalender.html']]) if(!readFileSync(filename,'utf8').includes('href="/'+newsSlug+'"')) errors.push(label+' missing News-Trading link');
if(!sitemap.includes('<loc>https://www.kling-trading.de/'+newsSlug+'</loc>')) errors.push('News article missing from sitemap');
if(errors.length){console.error('Editorial release audit FAILED:\n'+errors.map(e=>' - '+e).join('\n'));process.exitCode=1}
else console.log('Editorial release audit passed: 2 audited indexable articles, original SVGs, 2 isolated complete drafts, contextual links, schema & sitemap verified.');
