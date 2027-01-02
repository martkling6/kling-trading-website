#!/usr/bin/env python3
"""Read only public official release and stock-exchange calendars; publish one validated JSON.
Requires Python 3.11+ and lxml. --fixtures permits deterministic offline testing.
No orders, account data, paid APIs, authentication, forecasts or deployment."""
import argparse,calendar,concurrent.futures,datetime as D,json,re,sys,urllib.request
from pathlib import Path
from zoneinfo import ZoneInfo
from lxml import html

p=argparse.ArgumentParser()
p.add_argument('--as-of',type=D.date.fromisoformat,default=D.datetime.now(ZoneInfo('Europe/Berlin')).date())
p.add_argument('--fixtures',type=Path)
p.add_argument('--output',type=Path,default=Path('public/data/trading-calendar.json'))
a=p.parse_args();today=a.as_of;year=today.year
ny=ZoneInfo('America/New_York');berlin=ZoneInfo('Europe/Berlin')
fixed={'Fed':'https://www.federalreserve.gov/monetarypolicy/fomccalendars.htm','EZB':'https://www.ecb.europa.eu/press/calendars/mgcgc/html/index.en.html','NYSE':'https://www.nyse.com/trade/hours-calendars','LSE':'https://www.londonstockexchange.com/en/resources/markets-products/business-days','JPX':'https://www.jpx.co.jp/english/corporate/about-jpx/calendar/','CME':'https://www.cmegroup.com/trading-hours','Eurostat':'https://ec.europa.eu/eurostat/en/news/euro-indicators/release-calendar'}
sources={**fixed,f'BLS{year}':f'https://www.bls.gov/schedule/{year}/',f'BLS{year+1}':f'https://www.bls.gov/schedule/{year+1}/',f'BEA{year}':'https://www.bea.gov/news/schedule/full',f'BEA{year+1}':'https://www.bea.gov/news/schedule/next-year'}
fixture_names={'Fed':'fed','EZB':'ecb','NYSE':'nyse','LSE':'lse','JPX':'jpx','BLS2026':'bls2026','BLS2027':'bls27','BEA2026':'bea26','BEA2027':'bea'}
def fetch(k):
 url=sources[k]
 if a.fixtures: raw=(a.fixtures/fixture_names[k]).read_bytes()
 else:
  request=urllib.request.Request(url,headers={'User-Agent':'Mozilla/5.0 (compatible; KlingTradingCalendar/1.0; https://www.kling-trading.de/wirtschaftskalender.html)','Accept':'text/html','Cache-Control':'no-cache'})
  with urllib.request.urlopen(request,timeout=25) as response:
   if not response.url.startswith('https://'): raise ValueError('insecure redirect')
   raw=response.read(5_000_001)
 if not 2000<len(raw)<=5_000_000: raise ValueError(f'{k}: invalid document size')
 return html.fromstring(raw)
keys=['Fed','EZB','NYSE','LSE','JPX',f'BLS{year}',f'BLS{year+1}',f'BEA{year}',f'BEA{year+1}']
# Next-year calendars can legitimately be unpublished early in the year.
docs={}
with concurrent.futures.ThreadPoolExecutor(max_workers=4) as pool:
 futures={pool.submit(fetch,k):k for k in keys}
 for f in concurrent.futures.as_completed(futures):
  k=futures[f]
  try:docs[k]=f.result()
  except Exception as err:
   if k not in [f'BLS{year+1}',f'BEA{year+1}']:
    print(f'Required calendar unavailable: {k}: {err}',file=sys.stderr)
    raise
   print(f'Next year unavailable: {k}: {err}',file=sys.stderr)
def txt(node):return ' '.join(node.text_content().split())
def cells(row):return [txt(x) for x in row.xpath('th|td')]
events=[]
def add(dt,region,title,importance,source,kind):
 events.append({'when':dt.astimezone(D.timezone.utc).isoformat(timespec='minutes').replace('+00:00','Z'),'region':region,'title':title,'importance':importance,'source':source,'kind':kind})
bls_map=[('Consumer Price Index','US-Verbraucherpreise (CPI)','hoch','Inflation'),('Producer Price Index','US-Erzeugerpreise (PPI)','mittel','Inflation'),('Employment Situation','US-Arbeitsmarktbericht (NFP)','hoch','Arbeitsmarkt'),('Job Openings and Labor Turnover Survey','US-Offene Stellen (JOLTS)','mittel','Arbeitsmarkt'),('Employment Cost Index','US-Arbeitskostenindex (ECI)','mittel','Arbeitsmarkt')]
def bls(y):
 k=f'BLS{y}';doc=docs.get(k)
 if doc is None:return False
 counts={x[1]:0 for x in bls_map}
 for row in doc.xpath('//table[@class="release-list"]//tr'):
  c=cells(row)
  if len(c)!=3 or not c[1] or not re.fullmatch(r'\d{1,2}:\d{2} [AP]M',c[1]):continue
  for pref,title,imp,kind in bls_map:
   if c[2]==pref or c[2].startswith(pref+' for '):
    dt=D.datetime.strptime(c[0]+' '+c[1],'%A, %B %d, %Y %I:%M %p').replace(tzinfo=ny)
    if dt.year!=y:continue
    counts[title]+=1;add(dt,'USD',title,imp,k,kind);break
 # Do not silently publish an incomplete year from a blocked or redesigned response.
 return counts['US-Verbraucherpreise (CPI)']>=10 and counts['US-Arbeitsmarktbericht (NFP)']>=10 and counts['US-Erzeugerpreise (PPI)']>=10 and counts['US-Offene Stellen (JOLTS)']>=9
BEA_DATES='https://apps.bea.gov/API/signup/release_dates.json'
def bea_official_dates(y):
 # Only needed for the narrowly identified stale-year header case. Never
 # infer the publication year from the reporting period in a release title.
 if a.fixtures: raw=(a.fixtures/'bea-release-dates.json').read_bytes()
 else:
  request=urllib.request.Request(BEA_DATES,headers={'User-Agent':'Mozilla/5.0 (compatible; KlingTradingCalendar/1.0; https://www.kling-trading.de/wirtschaftskalender.html)','Accept':'application/json','Cache-Control':'no-cache'})
  with urllib.request.urlopen(request,timeout=25) as response:
   if not response.url.startswith('https://'):raise ValueError('insecure BEA JSON redirect')
   raw=response.read(5_000_001)
 if not 2000<len(raw)<=5_000_000:raise ValueError('BEA JSON: invalid document size')
 data=json.loads(raw);result={}
 for category in ('Personal Income and Outlays','Gross Domestic Product'):
  values=data[category]['release_dates']
  if not isinstance(values,list):raise ValueError(f'BEA JSON: invalid dates for {category}')
  instants=[]
  for value in values:
   dt=D.datetime.fromisoformat(value)
   if dt.tzinfo is None:raise ValueError('BEA JSON timestamp has no timezone')
   if dt.astimezone(ny).year==y:instants.append(dt.astimezone(D.timezone.utc))
  if len(instants)<10 or len(set(instants))!=len(instants):raise ValueError(f'BEA JSON: incomplete or duplicate {category} for {y}')
  result[category]=set(instants)
 return result

def bea(y):
 k=f'BEA{y}';doc=docs.get(k)
 if doc is None:return False
 headings={txt(x) for x in doc.xpath('//th') if re.fullmatch(r'Year 20\d\d',txt(x))}
 # The full source rolled into 2027 with a stale Year 2026 header.
 # Only accept a single preceding-year header on the current-year page;
 # require an exact independent match to official explicit-year timestamps.
 stale=(y==year and headings=={f'Year {y-1}'})
 if headings!={f'Year {y}'} and not stale:return False
 rows=[];dates={'Personal Income and Outlays':[],'Gross Domestic Product':[]}
 for row in doc.xpath('//tr[contains(@class,"scheduled-releases-type-press")]'):
  day=row.xpath('.//div[@class="release-date"]/text()');tm=row.xpath('.//small[@class="text-muted"]/text()');lab=row.xpath('.//td[contains(@class,"release-title")]/text()')
  if not (day and tm and lab):continue
  val=lab[0].strip()
  if val.startswith('Personal Income and Outlays'):title,imp,kind,category='US-Konsumausgaben (PCE)','hoch','Inflation','Personal Income and Outlays'
  elif val.startswith('GDP (Advance Estimate)'):title,imp,kind,category='US-BIP (erste Schätzung)','hoch','Wachstum','Gross Domestic Product'
  elif val.startswith('GDP (Second Estimate)'):title,imp,kind,category='US-BIP (zweite Schätzung)','mittel','Wachstum','Gross Domestic Product'
  elif val.startswith('GDP (Third Estimate)'):title,imp,kind,category='US-BIP (dritte Schätzung)','mittel','Wachstum','Gross Domestic Product'
  else:continue
  dt=D.datetime.strptime(f'{day[0].strip()} {y} {tm[0].strip()}','%B %d %Y %I:%M %p').replace(tzinfo=ny)
  dates[category].append(dt.astimezone(D.timezone.utc));rows.append((dt,title,imp,kind))
 if any(len(v)<10 for v in dates.values()):return False
 if stale:
  try:
   official=bea_official_dates(y)
   if any(len(v)!=len(set(v)) or set(v)!=official[c] for c,v in dates.items()):raise ValueError('HTML release dates and official JSON differ')
  except Exception as err:
   print(f'BEA {y}: stale heading could not be verified: {err}',file=sys.stderr)
   return False
  print(f'BEA {y}: stale heading verified against all {len(rows)} official JSON timestamps',file=sys.stderr)
 for dt,title,imp,kind in rows:add(dt,'USD',title,imp,k,kind)
 return True
def banks(y):
 fed=docs['Fed'];sections=fed.xpath(f'//div[contains(@class,"panel-heading")][.//a[contains(text(),"{y} FOMC Meetings")]]/..');n=0;m=0
 if not sections:return False
 for item in sections[0].xpath('.//div[contains(concat(" ",normalize-space(@class)," ")," fomc-meeting ")]'):
  month=item.xpath('.//*[contains(@class,"fomc-meeting__month")]//strong/text()');day=item.xpath('.//*[contains(@class,"fomc-meeting__date")]/text()')
  if not month or not day:continue
  days=re.findall(r'\d+',day[0]);val=month[0].strip()
  if not days:continue
  # FOMC can span month ends, e.g. "Apr/May 30-1".
  val=re.split(r'[/–-]',val)[-1].strip()
  month_num=next((i for i in range(1,13) if val.lower() in [calendar.month_name[i].lower(),calendar.month_abbr[i].lower()]),None)
  if not month_num:continue
  dt=D.datetime(y,month_num,int(days[-1]),14,0,tzinfo=ny)
  add(dt,'USD','Fed-Zinsentscheid (FOMC)','hoch','Fed','Zinsen');add(dt+D.timedelta(minutes=30),'USD','Fed-Pressekonferenz','hoch','Fed','Zinsen');n+=1
 for dt in docs['EZB'].xpath('//dt'):
  d=txt(dt)
  if not re.fullmatch(r'\d{2}/\d{2}/'+str(y),d):continue
  dd=dt.xpath('following-sibling::*[1][self::dd]')
  if dd and 'monetary policy meeting' in txt(dd[0]) and 'followed by press conference' in txt(dd[0]):
   day=D.datetime.strptime(d,'%d/%m/%Y').date()
   add(D.datetime.combine(day,D.time(14,15),berlin),'EUR','EZB-Zinsentscheid','hoch','EZB','Zinsen')
   add(D.datetime.combine(day,D.time(14,30),berlin),'EUR','EZB-Pressekonferenz','hoch','EZB','Zinsen');m+=1
 return n>=7 and (m>=7 if y!=year else m>=max(0,7-today.month))
def parse_markets(y):
 # NYSE table published years, footnote superscripts excluded from cells.
 nyse=docs['NYSE'];tabs=nyse.xpath('//table[.//th[contains(text(),"Holiday")]]')
 if not tabs:tabs=nyse.xpath('//table[contains(@class,"table-data")]')
 if not tabs:return None
 table=tabs[0]
 for sup in table.xpath('.//sup'):sup.drop_tree()
 rows=[cells(tr) for tr in table.xpath('.//tr')]
 if not rows:return None
 if str(y) in rows[0]:
  column=rows[0].index(str(y));closed=[]
  for row in rows[1:]:
   if column>=len(row):continue
   match=re.search(r'([A-Za-z]+) (\d{1,2})(?:\s|$|\()',row[column])
   if match:
    d=D.datetime.strptime(f'{match.group(1)} {match.group(2)} {y}','%B %d %Y').date();closed.append(str(d))
  early={}
  # The December 2026 redesign moved the footnotes from paragraphs to spans.
  for node in nyse.xpath('//p | //li | //span'):
   s=txt(node)
   if 'Each market will close early at 1:00 p.m.' not in s:continue
   for match in re.finditer(r'([A-Za-z]+) (\d{1,2}), (20\d\d)',s):
    if int(match.group(3))==y:
     d=D.datetime.strptime(' '.join(match.groups()),'%B %d %Y').date();early[str(d)]='13:00'
 elif y==2026 and rows[0][0]=='Holiday' and rows[0][1:]==['2027','2028','2029']:
  # NYSE rolled its public table forward on 26 December 2026. For the
  # remaining 2026 dates, use the official ICE/NYSE announcement, 23 Dec 2025:
  # https://ir.theice.com/press/news-details/2025/NYSE-Group-Announces-2026-2027-and-2028-Holiday-and-Early-Closings-Calendar/
  # Cash equities only; normal weekends remain handled by the client.
  # Limit this fallback to the known rollover, not failed/partial documents.
  closed=['2026-01-01','2026-01-19','2026-02-16','2026-04-03','2026-05-25','2026-06-19','2026-07-03','2026-09-07','2026-11-26','2026-12-25']
  early={'2026-11-27':'13:00','2026-12-24':'13:00'}
  print('NYSE 2026: using verified ICE announcement of 2025-12-23 after table rollover',file=sys.stderr)
 else:return None
 if len(closed)<8:return None
 # London cash market official holiday table.
 london=docs['LSE'];lclosed=[];learly={}
 for tr in london.xpath('//table//tr'):
  row=cells(tr)
  if len(row)<3 or not row[0].endswith(str(y)):continue
  try:d=D.datetime.strptime(row[0],'%A %d %B %Y').date()
  except ValueError:continue
  if 'NON-trading day' in row[2]:lclosed.append(str(d))
  elif '12:30' in row[2] and 'half day' in row[1].lower():learly[str(d)]='12:30'
 if (y!=year and len(lclosed)<7) or (y==year and not (lclosed or learly) and today.month<12):return None
 # Tokyo domestic equity holiday tables, including year-end exchange closure.
 jp=docs['JPX'];jclosed=[]
 for tab in jp.xpath('//table[@class="overtable"]'):
  heads=tab.xpath('preceding::h2[1]')
  if not heads or txt(heads[0])!=str(y):continue
  for tr in tab.xpath('.//tr'):
   row=cells(tr)
   if not row:continue
   match=re.match(r'([A-Za-z]+)\.?\s+(\d{1,2})',row[0])
   if not match:continue
   mon=match.group(1)
   month_num=next((i for i in range(1,13) if mon.lower() in [calendar.month_name[i].lower(),calendar.month_abbr[i].lower()]),None)
   if month_num:jclosed.append(str(D.date(y,month_num,int(match.group(2)))))
 if len(jclosed)<10:return None
 return {'tokio':(jclosed,{}),'london':(lclosed,learly),'newyork':(closed,early)}
valid_years=[];market_years=[]
for y in [year,year+1]:
 before=len(events)
 b=bls(y);e=bea(y);f=banks(y);m=parse_markets(y)
 if b and e and f and m:
  valid_years.append(y);market_years.append(m)
 else:
  del events[before:]
  if y==year:raise RuntimeError(f'Current-year sources incomplete: BLS={b} BEA={e} banks={f} markets={bool(m)}')
  print(f'Next-year sources not fully published: BLS={b} BEA={e} banks={f} markets={bool(m)}',file=sys.stderr)
end=D.date(valid_years[-1],12,31)
start=max(today-D.timedelta(days=1),D.date(year,1,1))
fixed_markets=[dict(id='tokio',name='Tokio',exchange='TSE',tz='Asia/Tokyo',periods=[['09:00','11:30'],['12:30','15:30']],source='JPX'),dict(id='london',name='London',exchange='LSE',tz='Europe/London',periods=[['08:00','16:30']],source='LSE'),dict(id='newyork',name='New York',exchange='NYSE',tz='America/New_York',periods=[['09:30','16:00']],source='NYSE')]
for m in fixed_markets:
 closed=[];early={}
 for my in market_years:
  c,e=my[m['id']];closed.extend(c);early.update(e)
 m['closed']=sorted(set(x for x in closed if str(start)<=x<=str(end)));m['early']={k:v for k,v in sorted(early.items()) if str(start)<=k<=str(end)}
events=[e for e in events if str(start)<=e['when'][:10]<=str(end)]
events=sorted(events,key=lambda e:(e['when'],e['title']))
if len({(e['when'],e['title']) for e in events})!=len(events):raise RuntimeError('Duplicate event data')
if a.output.exists():
 prev=json.loads(a.output.read_text())
 # Never shorten previously published coverage on transient partial source failures.
 if prev['end']>str(end):raise RuntimeError('Would shorten coverage; keeping previous file')
 # Guard against a feed suddenly changing or dropping most future events.
 old_future=[e for e in prev['events'] if e['when'][:10]>=str(today)]
 new_future=[e for e in events if e['when'][:10]>=str(today)]
 if len(old_future)>12 and len(new_future)<.75*len(old_future):raise RuntimeError('Large unexplained event loss; preserving old data')
data={'checked':str(today),'start':str(start),'end':str(end),'sources':sources,'markets':fixed_markets,'events':events}
a.output.parent.mkdir(exist_ok=True,parents=True)
temp=a.output.with_suffix('.tmp');temp.write_text(json.dumps(data,ensure_ascii=False,separators=(',',':'))+'\n');temp.replace(a.output)
print(f'{len(events)} selected releases, coverage {start}..{end}; official sources verified {today}')
