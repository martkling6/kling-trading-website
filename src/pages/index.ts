export const prerender = true;
import html from '../legacy/index.html?raw';
export function GET(){return new Response(html.replace(/(href|src)=(['"])style\.css\2/g,'$1=$2/style.css$2'),{headers:{'Content-Type':'text/html; charset=utf-8'}});}
