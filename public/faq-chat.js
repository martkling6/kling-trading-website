import { faq, match } from "./faq-chat-data.js";

// Browser-only FAQ. No telemetry, storage or outbound requests from chat input.
if(!document.querySelector("kling-faq-chat")){
const host=document.createElement("kling-faq-chat");
host.hidden=true;
const root=host.attachShadow({mode:"open"});
root.innerHTML="<link rel=\"stylesheet\" href=\"/faq-chat.css\"><button id=\"open\" class=\"launch\" aria-controls=\"panel\" aria-expanded=\"false\"><svg aria-hidden=\"true\" width=\"18\" height=\"18\" viewBox=\"0 0 24 24\" fill=\"none\" stroke=\"currentColor\" stroke-width=\"2\" stroke-linejoin=\"round\"><path d=\"M5 4h14a2 2 0 0 1 2 2v9a2 2 0 0 1-2 2h-8l-5 4v-4H5a2 2 0 0 1-2-2V6a2 2 0 0 1 2-2Z\"/><path d=\"M7 9h10M7 13h7\"/></svg>FAQ-Chat</button><section class=\"panel\" id=\"panel\" tabindex=\"-1\" hidden aria-label=\"Kling Trading FAQ-Chat\"><header class=\"bar\"><span class=\"icon\" aria-hidden=\"true\"><svg width=\"20\" height=\"20\" viewBox=\"0 0 24 24\" fill=\"none\" stroke=\"currentColor\" stroke-width=\"2\" stroke-linejoin=\"round\"><path d=\"M5 4h14a2 2 0 0 1 2 2v9a2 2 0 0 1-2 2h-8l-5 4v-4H5a2 2 0 0 1-2-2V6a2 2 0 0 1 2-2Z\"/><path d=\"M7 9h10M7 13h7\"/></svg></span><div class=\"title\"><strong>FAQ-Chat</strong><small>Automatische Antworten · kein Live-Chat</small></div><button id=\"reset\" class=\"quiet\" type=\"button\" aria-label=\"Verlauf leeren\" title=\"Verlauf leeren\">↺</button><button id=\"close\" class=\"quiet\" type=\"button\" aria-label=\"Chat schließen\" title=\"Chat schließen\">✕</button></header>\n<div class=\"log\" id=\"log\" role=\"log\" aria-live=\"polite\" aria-label=\"Chatverlauf\"></div><div class=\"controls\"><p class=\"hint\">Häufig gefragt</p><div class=\"chips\" id=\"chips\"></div><form class=\"composer\" id=\"form\"><label class=\"sr\" for=\"question\">Deine Frage</label><input id=\"question\" placeholder=\"z. B. Wann kommt die erste Auszahlung?\" maxlength=\"180\" autocomplete=\"off\" required><button class=\"send\" type=\"submit\">Senden</button></form><p class=\"foot\">Fragen bleiben im Browser und werden nicht gespeichert.</p></div></section>";
root.querySelector("link").addEventListener("load",()=>{host.hidden=false;},{once:true});
const extra={
 difference:["Intraday Trailing kann die Verlustgrenze schon während des Handels anheben. EOD passt sie typischerweise erst anhand des Tagesendwerts an. Die aktuell geltende Grenze kann bei beiden Modellen jederzeit relevant sein.","Drawdown-Modelle vergleichen","prop-trading-drawdown-arten.html"],
 restricted:["Dieser FAQ-Chat erklärt Regeln. Er liefert keine Handelssignale oder Beratung zu einzelnen Trades.","Risiken beim Prop Trading","risikohinweis.html"],
 pricing:["Preise und Rabatte können sich ändern. Der FAQ-Chat zeigt keine Live-Preise. Prüfe die Kosten im Vergleich und den verbindlichen Endpreis beim Anbieter.","Zum Anbietervergleich","anbietervergleich2027.html"],
 unknown:["Dazu finde ich keine sichere Antwort. Versuch es mit einem Begriff wie „EOD“, „erste Auszahlung“ oder „Konsistenzregel“.","Zum Anbietervergleich","anbietervergleich2027.html"]
};
const find=(id)=>faq.find(row=>row[0]===id);
const log=root.getElementById("log"), field=root.getElementById("question"), form=root.getElementById("form"), panel=root.getElementById("panel"), launch=root.getElementById("open");
function add(message,kind="answer",linkLabel,path){const p=document.createElement("p");p.className="bubble "+kind;p.textContent=message;if(path){const a=document.createElement("a");a.href=path.startsWith("https://")?path:"/"+path;a.textContent=linkLabel;if(path.startsWith("https://")){a.target="_blank";a.rel="noopener noreferrer";}p.append(a)}log.append(p);log.scrollTop=log.scrollHeight}
function ask(q,id){q=q.trim().slice(0,180);if(!q)return;add(q,"user"); const target=id||match(q);const row=find(target);const result=row?row.slice(3):extra[target];add(...[result[0],"answer",result[1],result[2]])}
function reset(){log.replaceChildren();add("Hi! Was möchtest du über Prop Trading wissen?");}
for(const [id,label] of [["eod","EOD-Drawdown"],["payout","Erste Auszahlung"],["consistency","Konsistenzregel"],["compare","Anbieter vergleichen"]]){
 const button=document.createElement("button");button.className="chip";button.type="button";button.textContent=label;button.addEventListener("click",()=>ask(find(id)[1],id));root.getElementById("chips").append(button);
}
form.addEventListener("submit",e=>{e.preventDefault();ask(field.value);field.value="";field.focus()});
root.getElementById("reset").addEventListener("click",()=>{reset();field.focus()});
function closePanel(){panel.hidden=true;launch.hidden=false;launch.setAttribute("aria-expanded","false");launch.focus()}
root.getElementById("close").addEventListener("click",closePanel);
panel.addEventListener("keydown",e=>{if(e.key==="Escape")closePanel()});
launch.addEventListener("click",()=>{panel.hidden=false;launch.setAttribute("aria-expanded","true");launch.hidden=true;panel.focus()});
reset();

document.body.append(host);
}
