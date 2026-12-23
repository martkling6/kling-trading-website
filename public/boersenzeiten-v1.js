import {loadData,sessionState,localDay,localInstant} from './trading-cockpit-v2.js';
const displayTime=d=>d.toLocaleTimeString('de-DE',{timeZone:'Europe/Berlin',hour:'2-digit',minute:'2-digit'});
const displayDay=d=>new Date(d+'T12:00Z').toLocaleDateString('de-DE',{timeZone:'Europe/Berlin',day:'2-digit',month:'2-digit',year:'numeric'});
export function upcomingHolidays(data,now){
 const today=localDay(now),out=[];
 for(const m of data.markets) {
   for(const date of m.closed) if(date>=today&&date<=data.end&&![0,6].includes(new Date(date+'T12:00Z').getUTCDay()))out.push({date,market:m.exchange,note:'Geschlossen',source:m.source});
   for(const [date,end] of Object.entries(m.early))if(date>=today&&date<=data.end)out.push({date,market:m.exchange,note:'Verkürzt · Schluss'+(m.exchange==='LSE'?'prozess ab ':' ')+displayTime(localInstant(date,end,m.tz))+' Uhr',source:m.source});
 }
 return out.sort((a,b)=>a.date.localeCompare(b.date)||a.market.localeCompare(b.market));
}
function renderStatus(root,data,now){
 for(const m of data.markets){
  const card=root.querySelector('[data-market="'+m.id+'"]');if(!card)continue;
  const state=sessionState(m,now,data);card.dataset.state=state.state;card.querySelector('[data-state]').textContent=state.status;card.querySelector('[data-detail]').textContent=state.detail;
  const day=localDay(now,m.tz),coverage=day>=data.start&&day<=data.end;
  const p=card.querySelector('[data-berlin-hours]');
  if(!coverage){p.textContent='Offiziellen Kalender prüfen.';continue}
  if([0,6].includes(new Date(day+'T12:00Z').getUTCDay())||m.closed.includes(day)){p.textContent='Heute kein regulärer Kassahandel.';continue}
  const early=m.early[day],hours=m.periods.map(([start,end])=>[start,early&&early<end?early:end]).filter(([a,b])=>a<b);
  p.textContent='Heute in Berlin: '+hours.map(([a,b])=>displayTime(localInstant(day,a,m.tz))+'–'+displayTime(localInstant(day,b,m.tz))).join(' und ')+' Uhr'+(early?' · verkürzt':'');
 }
 root.querySelector('[data-hours-date]').textContent=now.toLocaleString('de-DE',{timeZone:'Europe/Berlin',weekday:'short',day:'2-digit',month:'2-digit',hour:'2-digit',minute:'2-digit'})+' Uhr Berlin';
}
async function initialize(){
 const root=document.querySelector('[data-kt-hours]');if(!root)return;
 try{
  const data=await loadData();const now=new Date(),date=localDay(now);
  renderStatus(root,data,now);setInterval(()=>renderStatus(root,data,new Date()),60000);
  const rows=upcomingHolidays(data,now),body=root.querySelector('tbody'),newRows=[];
  for(const entry of rows){
   const tr=document.createElement('tr');
   for(const value of [displayDay(entry.date),entry.market,entry.note]){const td=document.createElement('td');td.textContent=value;tr.append(td)}
   const source=document.createElement('td'),link=document.createElement('a');link.textContent=entry.source;link.href=data.sources[entry.source];link.target='_blank';link.rel='noopener noreferrer';source.append(link);tr.append(source);newRows.push(tr);
  }
  body.replaceChildren(...newRows);
  const age=Date.parse(date)-Date.parse(data.checked)>3*86400000;
  root.querySelector('[data-hours-checked]').textContent='Quellenstand '+data.checked+' · Kalender bis '+data.end+'. '+(age?'Daten älter als drei Tage: offizielle Handelszeiten prüfen.':'Änderungen sind möglich.');
  root.querySelector('[data-hours-count]').textContent=rows.length+' erfasste kommende Sondertage'+(rows.length===0?' · offiziellen Börsenkalender prüfen':'');
 }catch{root.querySelector('[data-hours-count]').textContent='Aktualisierung derzeit nicht verfügbar. Gespeicherter Kalender und offizielle Quellen siehe unten.'}
}
if(typeof document!=='undefined')initialize();
