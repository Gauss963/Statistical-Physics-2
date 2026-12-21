<!doctype html>
<html lang="zh-Hant">
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Statistical Physics, Part 2 · 逐頁對照</title>
<style>
*{box-sizing:border-box}body{margin:0;background:#e8eaee;color:#203245;font:14px/1.5 -apple-system,BlinkMacSystemFont,"PingFang TC",sans-serif}
header{background:#112c43;color:white;border-bottom:3px solid #ff9e33;padding:12px 2vw;display:flex;align-items:center;gap:14px;flex-wrap:wrap}b{font:600 20px/1.2 Georgia,serif}header a{color:#d9eafa;text-decoration:none}header a:first-of-type{margin-left:auto}
nav{display:flex;align-items:center;gap:9px;flex-wrap:wrap;padding:10px 2vw;background:#fff;border-bottom:1px solid #ccd4dd}
button,select,input{font:inherit;color:inherit;padding:4px 8px;border:1px solid #b3bfca;border-radius:5px;background:#fff;min-height:31px}button,select{cursor:pointer}button:hover,button[aria-pressed=true]{color:white;background:#12557d}button:disabled{opacity:.45;cursor:default}
select{max-width:min(27vw,330px)}#graph{max-width:164px}input[type=number]{width:75px}#tag{width:102px}form{display:flex;gap:5px;align-items:center}
aside{padding:9px 2vw;display:flex;gap:10px;align-items:center;flex-wrap:wrap;min-height:49px}#info{font-weight:600;margin-right:auto}#hits{display:flex;flex-wrap:wrap;gap:4px}#hits button{font:13px Georgia,serif;min-height:26px}
main{display:grid;grid-template-columns:1fr 1fr;gap:12px;padding:0 1.5vw 14px}.panel{min-width:0;background:#dce2e9;border-radius:6px;overflow:hidden}
h2{display:flex;align-items:center;gap:8px;background:#f8f9fb;font-size:14px;margin:0;padding:7px 12px;min-height:45px}
h2 a{color:#12557d;text-decoration:none}h2 span{margin-left:auto;font-weight:400}
.pane{height:calc(100dvh - 221px);min-height:400px;overflow:auto;overscroll-behavior:contain;padding:6px}
img{display:block;width:var(--zoom,100%);background:white;box-shadow:0 1px 5px #10293e20;margin:0 auto}
#note{padding:0 2vw 14px;color:#4d6071}.blank{background:white;color:#506071;padding:40px;text-align:center}#error{color:#9d2c15}output{font-variant-numeric:tabular-nums}
@media(max-width:750px){main{grid-template-columns:1fr}select{max-width:85vw}.pane{min-height:260px;height:65dvh}header a:first-of-type{margin-left:0}nav{gap:7px}}
</style>
<header><b>Statistical Physics, Part 2</b>逐頁對照<a href="main.pdf">新版 PDF ↗</a><a href="Statistical-Physics-2.pdf">原稿 PDF ↗</a><a href="PROOFREADING.md">校對紀錄 ↗</a></header>
<nav>
<button id="prev" aria-label="上一張掃描頁">←</button><label>掃描頁 <input id="scan" type="number" min="1" max="397"> / 397</label><button id="next" aria-label="下一張掃描頁">→</button>
<select id="section" aria-label="選擇章節"></select><select id="graph" aria-label="選擇插圖"></select>
<form id="search"><input id="tag" aria-label="公式編號" placeholder="式 90.4" autocomplete="off"><button>查公式</button></form>
<button id="minus" aria-label="縮小">−</button><output id="scale">100%</output><button id="plus" aria-label="放大">＋</button><button id="fit">適合欄寬</button>
</nav>
<aside><span id="info"></span><span id="error" role="status"></span><div id="hits"></div></aside>
<main>
<div class="panel"><h2><a id="oldLink" target="_blank"></a><span id="folio"></span></h2><div class="pane" id="left"><img id="old" alt="原稿掃描頁"></div></div>
<div class="panel"><h2><a id="newLink" target="_blank"></a><span id="range"></span><button id="back" aria-label="新版上一頁">‹</button><button id="forward" aria-label="新版下一頁">›</button></h2><div class="pane" id="right"><img id="new" alt="新版頁面"><div id="blank" class="blank" hidden>原稿此頁留白，重排時已合併。</div></div></div>
</main>
<div id="note">← → 切換原稿掃描頁，右欄的 ‹ › 可獨立翻動新版。頁碼範圍包含跨頁文字與浮動插圖。點上方公式或圖名可切到對應頁，點欄名可開啟該頁原圖。新版第 1、2 頁為自製封面與留白。</div>
<script>
const data=__DATA__;
const el=id=>document.getElementById(id), opt=(id,label,v)=>el(id).add(new Option(label,v));
const path=(kind,p)=>'proof/'+kind+'/'+String(p).padStart(3,'0')+'.png';
let n=1,p=1,zoom=100;
const jump=(v,q)=>{const h='#'+v+(q?'/'+q:'');if(location.hash!==h)location.hash=h;else refresh()};
const chapters=[[1,'出版資料與封面'],[2,'系列書目'],[3,'書名與版權'],[5,'目錄'],[8,'符號表'],[9,'序言'],...data.sections,[394,'索引前留白'],[395,'索引']];
for(const [v,label] of chapters)opt('section',label,v);
opt('graph','選擇插圖','');
for(const [label,v,,q] of data.figures)opt('graph',label,v+'/'+q);
function setPage(q){
 p=Math.min(316,Math.max(0,Number(q)||0));
 const pic=el('new'), link=el('newLink');
 pic.style.display=p?'block':'none';el('blank').hidden=!!p;
 if(p){link.href=pic.src=path('new',p)}else link.removeAttribute('href');
 link.textContent=p?'新版 PDF · '+p+' / 316':'新版';
 el('back').disabled=p<=1;el('forward').disabled=!p||p>=316;
 el('right').scrollTo(0,0);
}
function refresh(){
 const [s,q]=location.hash.slice(1).split('/').map(Number);
 n=Number.isInteger(s)&&s>=1&&s<=397?s:1;
 const [scan,folio,title,section,anchor,a,b,file,line,tags,graphs]=data.pages[n-1];
 el('error').textContent='';el('scan').value=n;
 el('prev').disabled=n===1;el('next').disabled=n===397;
 el('section').value=chapters.filter(x=>x[0]<=n).at(-1)[0];
 el('graph').value='';el('info').textContent=(title==='Blank'?'原稿留白，對應正文結尾':title)+(file?'　'+file+(line?'  L'+line:''):'');
 el('folio').textContent=folio?'原書頁碼 '+folio:'';
 el('range').textContent=a?'對應 '+a+(a!==b?'–'+b:''):'';
 el('oldLink').textContent='原稿 · '+n+' / 397';
 el('oldLink').href=el('old').src=path('old',n);
 el('left').scrollTo(0,0);
 setPage(q||anchor);
 const hits=el('hits');hits.replaceChildren();
 function hit(label,page){const btn=document.createElement('button');btn.textContent=label;btn.title='新版 PDF 第 '+page+' 頁';btn.onclick=()=>setPage(page);hits.append(btn)}
 if(n===394)hit('索引',314);
 if(n===1){hit('TikZ 封面',1);hit('留白',2)}
 for(const [t,v,j] of data.eqs)if(v===n)hit('('+t+')',j);
 for(const [t,v,,j] of data.figures)if(v===n)hit(t,j);
}
function step(dir){if(n+dir>0&&n+dir<=397)jump(n+dir)}
el('next').onclick=()=>step(1);el('prev').onclick=()=>step(-1);
el('back').onclick=()=>setPage(p-1);el('forward').onclick=()=>setPage(p+1);
el('scan').onchange=e=>{const v=Number(e.target.value);if(Number.isInteger(v)&&v>=1&&v<=397)jump(v);else e.target.value=n};
el('section').onchange=e=>jump(+e.target.value);
el('graph').onchange=e=>{if(e.target.value)jump(...e.target.value.split('/'))};
el('search').onsubmit=e=>{e.preventDefault();const t=el('tag').value.replace(/[()\s]/g,'').toLowerCase();const a=data.eqs.filter(r=>r[0].toLowerCase()===t);if(a.length===1)jump(a[0][1],a[0][2]);else {
 const err=el('error');err.textContent=a.length?'請選習題所在的掃描頁　':'查無此式，請輸入完整編號。';
 for(const [,v,j] of a){const btn=document.createElement('button');btn.textContent=v;btn.onclick=()=>jump(v,j);err.append(btn)}
}};
function scale(x){zoom=Math.min(260,Math.max(60,x));document.documentElement.style.setProperty('--zoom',zoom+'%');el('scale').textContent=zoom+'%'}
el('minus').onclick=()=>scale(zoom-20);el('plus').onclick=()=>scale(zoom+20);el('fit').onclick=()=>scale(100);
window.onkeydown=e=>{if(['INPUT','SELECT'].includes(e.target.tagName)||e.altKey||e.ctrlKey||e.metaKey)return;if(e.key==='ArrowRight')step(1);if(e.key==='ArrowLeft')step(-1)};
window.onhashchange=refresh;refresh();
</script></html>
