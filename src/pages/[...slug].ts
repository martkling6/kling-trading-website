export const prerender = true;
const pages = import.meta.glob('../legacy/*.html', { query: '?raw', import: 'default', eager: true }) as Record<string, string>;
const canonical: Record<string,string> = {
  'index.html':'','vergleich.html':'anbietervergleich2027',
  'post-einf%C3%BChrung-in-0dte-optionen.html':'post/einf%C3%BChrung-in-0dte-optionen',
  'post-einfuehrung-in-0dte-optionen.html':'post/einf%C3%BChrung-in-0dte-optionen',
  'post-topstepx-plattform.html':'post/topstepx-plattform',
  'post-der-trailing-drawdown.html':'post/der-trailing-drawdown',
  'post-prop-trading-steuern.html':'post/prop-trading-steuern',
  'post-so-meisterst-du-die-neuen-trading-regeln-mit-the-trading-pit.html':'post/so-meisterst-du-die-neuen-trading-regeln-mit-the-trading-pit',
  'the5ers.html':'th5ers'
};
function slug(file:string){return canonical[file] ?? file.replace(/\.html$/,'');}
const entries=Object.entries(pages).map(([path,html])=>({file:path.split('/').pop()!,html}));
const routeMap = new Map<string,string>();
for (const {file,html} of entries) {
 const path = decodeURIComponent(slug(file));
 if (!routeMap.has(path) || file === 'anbietervergleich2027.html' || file === 'post-einf%C3%BChrung-in-0dte-optionen.html') routeMap.set(path,html);
}
export function getStaticPaths(){return [...routeMap.keys()].filter(Boolean).map(path=>({params:{slug:path}}));}
export function GET({params}:{params:{slug?:string}}){
 const path=decodeURIComponent(params.slug??'');
 let html=routeMap.get(path);
 if(!html)return new Response('Not found',{status:404});
 html=html.replace(/(href|src)=(["'])style\.css\2/g,'$1=$2/style.css$2');
 html=html.replace(/href=(["'])(?!https?:|mailto:|tel:|#|\/)([^"']+\.html)(#[^"']*)?\1/g,(_m,q,file,hash='')=>{
  const dest=decodeURIComponent(slug(file));
  return 'href='+q+'/'+dest+(hash||'')+q;
 });
 return new Response(html,{headers:{'Content-Type':'text/html; charset=utf-8'}});
}
