const BERLIN='Europe/Berlin';
const REMOTE='https://raw.githubusercontent.com/martkling6/kling-trading-website/main/public/data/trading-calendar.json';
const LOCAL='/data/trading-calendar.json';
const fmt=new Map();
function formatter(zone){if(!fmt.has(zone))fmt.set(zone,new Intl.DateTimeFormat('en-CA',{timeZone:zone,year:'numeric',month:'2-digit',day:'2-digit',hour:'2-digit',minute:'2-digit',second:'2-digit',hourCycle:'h23'}));return fmt.get(zone)}
function localParts(date,zone){const p={};for(const x of formatter(zone).formatToParts(date))if(x.type!=='literal')p[x.type]=x.value;return p}
export function localDay(date,zone=BERLIN){const p=localParts(date,zone);return p.year+'-'+p.month+'-'+p.day}
function localTime(date,zone=BERLIN){const p=localParts(date,zone);return p.hour+':'+p.minute}
function addDays(day,n){const d=new Date(day+'T12:00:00Z');d.setUTCDate(d.getUTCDate()+n);return d.toISOString().slice(0,10)}
function weekday(day){return new Date(day+'T12:00Z').getUTCDay()}
export function localInstant(day,time,zone){
  const [y,m,d]=day.split('-').map(Number),[h,mi]=time.split(':').map(Number);
  const target=Date.UTC(y,m-1,d,h,mi);let guess=target;
  for(let i=0;i<4;i++){const p=localParts(new Date(guess),zone);const shown=Date.UTC(+p.year,+p.month-1,+p.day,+p.hour,+p.minute,+p.second);
    if(shown===target)return new Date(guess);guess+=target-shown}
  throw new Error('Unauflösbare Ortszeit');
}
function windows(m,day,data){
  if(day<data.start||day>data.end||[0,6].includes(weekday(day))||m.closed.includes(day))return [];
  const early=m.early[day],hours=m.periods.map(([start,end])=>[start,early&&early<end?early:end]).filter(([a,b])=>a<b);
  return hours.map(([start,end])=>[localInstant(day,start,m.tz),localInstant(day,end,m.tz)]);
}
export function sessionState(m,now,data){
  const today=localDay(now,m.tz);
  if(today<data.start||today>data.end)return {status:'Kalender prüfen',detail:'Datenzeitraum überschritten',state:'unknown'};
  const w=windows(m,today,data);const active=w.find(([a,b])=>now>=a&&now<b);
  if(active)return {status:'Geöffnet',detail:'bis '+localTime(active[1])+' Uhr',state:'open'};
  let next=null;
  for(let i=0;i<=7&&!next;i++)next=windows(m,addDays(today,i),data).find(([a])=>a>now)?.[0]??null;
  if(!next)return {status:'Geschlossen',detail:'Nächste Zeit prüfen',state:'unknown'};
  const same=localDay(next)===localDay(now),mins=Math.ceil((next-now)/60000);
  const timeStr=localTime(next)+' Uhr';
  const dateStr=next.toLocaleDateString('de-DE',{timeZone:BERLIN,day:'2-digit',month:'2-digit'});
  return {status:w.length&&now<w[0][0]?timeStr:w.length&&now<w.at(-1)[1]?'Handelspause':'Geschlossen',detail:same?(now<w[0]?.[0]?'öffnet in '+Math.floor(mins/60)+'h '+mins%60+'m':'ab '+timeStr):dateStr+' · '+timeStr,state:'closed'};
}
export function selectHomeEvents(data,now){
  const today=localDay(now);
  if(today<data.start||today>data.end)return {heading:'Datenstand prüfen',events:[],expired:true};
  const day=data.events.filter(e=>localDay(new Date(e.when))===today);
  if(day.length)return {heading:'Wichtige Termine heute',events:day.sort((a,b)=>a.when.localeCompare(b.when)||Number(b.importance==='hoch')-Number(a.importance==='hoch')).slice(0,4)};
  const future=data.events.filter(e=>new Date(e.when)>now).slice(0,3);
  return {heading:'Nächste erfasste Termine',events:future};
}
function holidayNote(data,now){
  const day=localDay(now);if(day<data.start||day>data.end)return 'Börsenkalender prüfen: Datenzeitraum überschritten.';
  for(let i=0;i<=7;i++){const d=addDays(day,i),special=data.markets.flatMap(m=>m.closed.includes(d)?[m.exchange+' geschlossen']:m.early[d]?[m.exchange+' verkürzt']:[]);
    if(special.length)return (i===0?'Heute':d.slice(8)+'.'+d.slice(5,7)+'.')+': '+special.join(' · ')+' (Kassa).'}
  return 'Kassabörsen: keine erfassten Feiertagsänderungen in den nächsten 7 Tagen.';
}
const el=(tag,cls)=>Object.assign(document.createElement(tag),cls?{className:cls}:{});
function homeRender(root,data,now){
  root.querySelector('[data-kt-date]').textContent=now.toLocaleDateString('de-DE',{timeZone:BERLIN,weekday:'short',day:'2-digit',month:'2-digit',year:'numeric'});
  for(const m of data.markets){
    const c=root.querySelector('[data-market="'+m.id+'"]');if(!c)continue;
    const s=sessionState(m,now,data);c.dataset.state=s.state;c.querySelector('[data-state]').textContent=s.status;c.querySelector('[data-detail]').textContent=s.detail;
  }
  const selection=selectHomeEvents(data,now);
  root.querySelector('[data-kt-events-title]').textContent=selection.heading+(selection.heading==='Nächste erfasste Termine'?' · heute keine erfasst':'');
  const list=root.querySelector('[data-kt-events]');list.replaceChildren();
  if(!selection.events.length){const p=el('p','kt-empty');p.textContent=selection.expired?'Datenzeitraum überschritten. Bitte offizielle Kalender prüfen.':'Keine weiteren erfassten Termine im Datenzeitraum.';list.append(p)}
  for(const ev of selection.events){
    const date=new Date(ev.when),row=el('li','kt-event'),time=el('div','kt-time'),val=el('strong'),sub=el('small'),desc=el('div'),a=el('a'),kind=el('small'),badge=el('span','kt-badge '+(ev.importance==='hoch'?'high':'medium'));
    val.textContent=localTime(date);sub.textContent=localDay(date)===localDay(now)?date<now?'vorbei':'Uhr':date.toLocaleDateString('de-DE',{timeZone:BERLIN,day:'2-digit',month:'2-digit'});
    time.append(val,sub);a.textContent=ev.title;a.href=data.sources[ev.source];a.target='_blank';a.rel='noopener noreferrer';kind.textContent=ev.kind+' · '+ev.region;desc.append(a,kind);badge.textContent=ev.importance;row.append(time,desc,badge);list.append(row);
  }
  root.querySelector('[data-kt-holiday]').textContent=holidayNote(data,now);
  const old=Date.parse(localDay(now))-Date.parse(data.checked)>3*86400000;
  root.querySelector('[data-kt-checked]').textContent='Quellenstand '+data.checked.slice(8)+'.'+data.checked.slice(5,7)+'.'+data.checked.slice(0,4)+(old?' · älter als 3 Tage, offizielle Termine gegenprüfen.':' · geplante Termine, Änderungen möglich.');
}
export function calendarRender(root,data,now){
  const today=localDay(now);
  const range=root.querySelector('[data-range]'),region=root.querySelector('[data-region]'),importance=root.querySelector('[data-importance]');
  const body=root.querySelector('tbody'),newRows=[];
  for(const entry of data.events){
    const tr=el('tr');tr.dataset.when=entry.when;tr.dataset.region=entry.region;tr.dataset.importance=entry.importance;
    const date=new Date(entry.when);
    for(const text of [date.toLocaleDateString('de-DE',{timeZone:BERLIN,day:'2-digit',month:'2-digit',year:'numeric'}),localTime(date),entry.region,entry.title,entry.importance]){
      const td=el('td');td.textContent=text;tr.append(td)
    }
    const source=el('td'),a=el('a');a.textContent=entry.source.replace(/\d{2,4}$/,'');a.href=data.sources[entry.source];a.target='_blank';a.rel='noopener noreferrer';source.append(a);tr.append(source);newRows.push(tr);
  }
  body.replaceChildren(...newRows);
  const rows=[...body.querySelectorAll('tr[data-when]')];
  const aged=Date.parse(today)-Date.parse(data.checked)>3*86400000;
  root.querySelector('[data-calendar-checked]').textContent='Quellenstand '+data.checked+' · Datenzeitraum bis '+data.end+'. '+(aged?'Datenstand älter als 3 Tage, offizielle Termine gegenprüfen.':'Termine können sich kurzfristig ändern.');
  const apply=()=>{
    const r=range.value,until=r==='today'?today:r==='week'?addDays(today,6):r==='month'?addDays(today,30):data.end;
    let n=0;
    for(const tr of rows){
      const day=localDay(new Date(tr.dataset.when));
      tr.hidden=!(day>=today&&day<=until&&(region.value==='all'||tr.dataset.region===region.value)&&(importance.value==='all'||tr.dataset.importance===importance.value));if(!tr.hidden)n++;
    }
    root.querySelector('[data-count]').textContent=n+' erfasste '+(n===1?'Veröffentlichung':'Veröffentlichungen')+(n===0?' · Bitte auch die offiziellen Kalender prüfen.':'');
  };
  for(const input of [range,region,importance])input.addEventListener('change',apply);
  apply();
}
export function calculatePosition({budget,stop,tickValue,cost=0,limit=null}){
  if(![budget,stop,tickValue,cost].every(Number.isFinite)||budget<=0||stop<=0||tickValue<=0||cost<0||limit!==null&&(!Number.isInteger(limit)||limit<0))return null;
  const unitRisk=stop*tickValue+cost;
  if(!Number.isFinite(unitRisk)||unitRisk<=0)return null;
  let quantity=Math.floor(budget/unitRisk);
  if(!Number.isSafeInteger(quantity))return null;
  if(limit!==null)quantity=Math.min(quantity,limit);
  return {quantity,unitRisk,totalRisk:quantity*unitRisk,remaining:Math.max(0,budget-quantity*unitRisk)};
}
function calculator(root){
  const form=root.querySelector('form'),instrument=form.elements.instrument,custom=form.elements.tickValue;
  const values={ES:12.5,MES:1.25,NQ:5,MNQ:.5};
  const currency=form.elements.currency,output=root.querySelector('[data-result]'),presetInfo=root.querySelector('[data-preset]');
  const update=()=>{
    const preset=Object.hasOwn(values,instrument.value);
    custom.disabled=preset;currency.disabled=preset;if(preset){custom.value=values[instrument.value];currency.value='USD';presetInfo.textContent='Tickgröße 0,25 Punkte · CME';}else presetInfo.textContent='Eigener Wert pro Tick/Einheit in gleicher Währung';
    const num=name=>form.elements[name].value.trim()===''?NaN:Number(form.elements[name].value);
    form.elements.stop.step=preset?'1':'any';
    if(preset&&!Number.isInteger(num('stop'))){output.textContent='Für Futures bitte einen Stop-Abstand in ganzen Ticks eingeben.';return}
    const cost=form.elements.cost.value.trim()===''?0:num('cost');const limit=form.elements.limit.value.trim()===''?null:num('limit');
    const risk=calculatePosition({budget:num('budget'),stop:num('stop'),tickValue:num('tickValue'),cost,limit});
    if(!risk){output.textContent='Bitte gültige positive Werte eingeben.';return}
    const money=new Intl.NumberFormat('de-DE',{style:'currency',currency:currency.value,maximumFractionDigits:2});
    const rows=[['Rechnerische Obergrenze',risk.quantity+' '+(preset?'Kontrakt(e)':'Einheit(en)')],['Planrisiko pro Einheit',money.format(risk.unitRisk)],['Planrisiko insgesamt',money.format(risk.totalRisk)],['Nicht genutztes Risikobudget',money.format(risk.remaining)]];
    output.replaceChildren();
    for(const [k,v] of rows){const row=el('div'),a=el('span'),b=el('strong');a.textContent=k;b.textContent=v;row.append(a,b);output.append(row)}
  };
  form.addEventListener('input',update);form.addEventListener('change',update);form.addEventListener('submit',e=>{e.preventDefault();update()});update();
}
function validData(data){
  const goodDay=d=>typeof d==='string'&&/^\d{4}-\d{2}-\d{2}$/.test(d)&&Number.isFinite(Date.parse(d));
  const sources=data?.sources;
  if(!sources||!goodDay(data.checked)||!goodDay(data.start)||!goodDay(data.end)||data.start>data.end||data.checked>addDays(localDay(new Date()),1)||!Array.isArray(data.events)||data.events.length<10||data.events.length>500||!Array.isArray(data.markets)||data.markets.length!==3)return false;
  const hosts=new Set(['www.bls.gov','www.bea.gov','www.federalreserve.gov','www.ecb.europa.eu','www.nyse.com','www.londonstockexchange.com','www.jpx.co.jp','www.cmegroup.com','ec.europa.eu']);
  if(!Object.values(sources).every(u=>{try{const url=new URL(u);return url.protocol==='https:'&&hosts.has(url.hostname)}catch{return false}}))return false;
  const knownIds=['tokio','london','newyork'];
  return data.events.every(e=>typeof e.title==='string'&&e.title.length<=100&&['USD','EUR'].includes(e.region)&&['hoch','mittel'].includes(e.importance)&&sources[e.source]&&Number.isFinite(Date.parse(e.when)))&&data.markets.every(m=>knownIds.includes(m.id)&&['Asia/Tokyo','Europe/London','America/New_York'].includes(m.tz)&&Array.isArray(m.periods)&&m.periods.every(p=>Array.isArray(p)&&p.length===2&&p.every(t=>/^\d{2}:\d{2}$/.test(t)))&&Array.isArray(m.closed)&&m.closed.every(goodDay)&&m.early&&Object.values(m.early).every(x=>/^\d{2}:\d{2}$/.test(x)));
}
export async function loadData(){
  const controller=new AbortController(),timer=setTimeout(()=>controller.abort(),3500);
  let current=null;
  try{
    const response=await fetch(REMOTE,{credentials:'omit',referrerPolicy:'no-referrer',signal:controller.signal,cache:'no-store'});
    if(response.ok){const candidate=await response.json();if(validData(candidate)&&candidate.end>=localDay(new Date()))current=candidate}
  }catch{}finally{clearTimeout(timer)}
  if(current)return current;
  const response=await fetch(LOCAL,{credentials:'same-origin'});if(!response.ok)throw Error('Kalender offline');
  const data=await response.json();if(!validData(data))throw Error('Kalenderformat');
  return data;
}
async function initialize(){
  const home=document.querySelector('[data-kt-home]'),calendar=document.querySelector('[data-kt-calendar]'),calc=document.querySelector('[data-kt-calculator]');
  if(calc)calculator(calc);
  if(!home&&!calendar)return;
  try {
    const data=await loadData();
    if(home){const render=()=>homeRender(home,data,new Date());render();setInterval(render,60000)}
    if(calendar)calendarRender(calendar,data,new Date());
  }catch(e){if(home){home.querySelector('[data-kt-events-title]').textContent='Termindaten derzeit nicht verfügbar';home.querySelector('[data-kt-checked]').textContent='Offizielle Quellen im Wirtschaftskalender prüfen.'}if(calendar)calendar.querySelector('[data-count]').textContent='Filter derzeit nicht verfügbar. Geplante Termine aus dem gespeicherten Stand siehe Tabelle.'}
}
if(typeof document!=='undefined')initialize();
