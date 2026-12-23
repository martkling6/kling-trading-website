import assert from 'node:assert/strict';
import {readFileSync} from 'node:fs';
import {sessionState,localDay,selectHomeEvents,calculatePosition} from '../public/trading-cockpit-v1.js';
const data=JSON.parse(readFileSync('public/data/trading-calendar.json','utf8')),market=id=>data.markets.find(m=>m.id===id);
const d=s=>new Date(s);
assert.ok(data.events.length>=10);
assert.equal(new Set(data.events.map(e=>e.when+'|'+e.title)).size,data.events.length);
if(data.start<='2026-12-23' && data.end>='2027-12-31'){
assert.equal(selectHomeEvents(data,d('2026-12-23T11:00Z')).events.length,2);
assert.equal(selectHomeEvents(data,d('2026-12-25T12:00Z')).heading,'Nächste erfasste Termine');
assert.equal(selectHomeEvents(data,d('2028-01-03T12:00Z')).expired,true);
assert.equal(sessionState(market('newyork'),d('2027-03-15T12:00Z'),data).status,'14:30 Uhr'); // US daylight saving before Germany
assert.equal(sessionState(market('newyork'),d('2027-04-01T12:00Z'),data).status,'15:30 Uhr');
assert.equal(sessionState(market('newyork'),d('2026-12-24T17:59Z'),data).state,'open');
assert.equal(sessionState(market('newyork'),d('2026-12-24T18:00Z'),data).state,'closed');
assert.equal(sessionState(market('newyork'),d('2026-12-25T16:00Z'),data).state,'closed');
assert.equal(sessionState(market('tokio'),d('2027-01-04T02:45Z'),data).status,'Handelspause');
assert.equal(sessionState(market('london'),d('2027-12-24T13:00Z'),data).state,'closed');
}
assert.equal(localDay(d('2027-03-28T22:30Z')),'2027-03-29');
assert.equal(calculatePosition({budget:100,stop:20,tickValue:1.25,cost:1}).quantity,3);
assert.equal(calculatePosition({budget:100,stop:20,tickValue:12.5,cost:1}).quantity,0);
assert.equal(calculatePosition({budget:100,stop:20,tickValue:1.25,limit:2}).quantity,2);
assert.equal(calculatePosition({budget:100,stop:0,tickValue:1.25}),null);
assert.equal(calculatePosition({budget:100,stop:20,tickValue:1.25,limit:-1}),null);
assert.equal(calculatePosition({budget:100,stop:20,tickValue:0.5,cost:1}).quantity,9);
console.log('Calendar selection, timezone/DST, holidays, Tokyo lunch break and risk calculator verified.');
