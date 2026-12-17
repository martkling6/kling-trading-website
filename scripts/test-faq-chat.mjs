import test from 'node:test';
import assert from 'node:assert/strict';
import { readFile } from 'node:fs/promises';
import { faq, match } from '../public/faq-chat-data.js';

const cases = [
  [
    "Was ist EOD?",
    "eod"
  ],
  [
    "Unterschied zwischen EOD und Trailing Drawdown",
    "difference"
  ],
  [
    "statischer Drawdown",
    "static"
  ],
  [
    "Tagesverlustlimit",
    "risk"
  ],
  [
    "Wann kommt die erste Auszahlung?",
    "payout"
  ],
  [
    "Konsistenzregel",
    "consistency"
  ],
  [
    "Sim Funded",
    "funded"
  ],
  [
    "Was ist Prop Trading?",
    "challenge"
  ],
  [
    "Prop Firmen vergleichen",
    "compare"
  ],
  [
    "Auszahlung Bulenox",
    "bulenox"
  ],
  [
    "Welche Regeln hat FTMO?",
    "ftmo"
  ],
  [
    "NXT Gebühren",
    "npt"
  ],
  [
    "Rabatt MyFundedFutures",
    "mff"
  ],
  [
    "Was kostet das?",
    "pricing"
  ],
  [
    "Welche Preise gelten?",
    "pricing"
  ],
  [
    "Gib ein Signal",
    "restricted"
  ],
  [
    "Pizza mit Käse",
    "unknown"
  ]
];
for (const [question, answer] of cases) test(question, () => assert.equal(match(question), answer));
test('Lokale Zielseiten stehen in der Sitemap', async () => {
  const sitemap = await readFile(new URL('../public/sitemap.xml', import.meta.url), 'utf8');
  for (const [id,,,,, href] of faq) if (!href.startsWith('https://')) {
    assert.ok(sitemap.includes('https://www.kling-trading.de/'+href+'</loc>'), id+' → '+href);
  }
});
test('FAQ erscheint nach dem echten Astro-Build genau einmal; Pflichtseiten bleiben unverändert', async () => {
  for (const file of ['index.html','anbietervergleich2027.html','prop-trading-auszahlung.html','impressum.html','datenschutz.html','risikohinweis.html']) {
    const html = await readFile(new URL('../dist/'+file, import.meta.url), 'utf8');
    const hits = html.match(/<script type="module" src="\/faq-chat\.js"><\/script>/g) ?? [];
    assert.equal(hits.length, /^(impressum|datenschutz|risikohinweis)/.test(file) ? 0 : 1, file);
  }
});
