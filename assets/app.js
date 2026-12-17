const $=id=>document.getElementById(id);
const tg=$('tg');
const SUN='<svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><circle cx="12" cy="12" r="5"/><path d="M12 1v2M12 21v2M4.2 4.2l1.4 1.4M18.4 18.4l1.4 1.4M1 12h2M21 12h2M4.2 19.8l1.4-1.4M18.4 5.6l1.4-1.4"/></svg>';
const MOON='<svg width="14" height="14" viewBox="0 0 24 24" fill="currentColor"><path d="M21 12.8A9 9 0 1 1 11.2 3a7 7 0 0 0 9.8 9.8z"/></svg>';
const jget=(k,d)=>{try{return JSON.parse(localStorage.getItem(LS+k))??d}catch(e){return d}};
const jset=(k,v)=>localStorage.setItem(LS+k,JSON.stringify(v));
function setT(l){document.body.classList.toggle('light',l);tg.innerHTML=(l?MOON+' ليلي':SUN+' نهاري');localStorage.setItem('intensivist_theme',l?'l':'d')}
tg.onclick=()=>setT(!document.body.classList.contains('light'));
setT(localStorage.getItem('intensivist_theme')==='l');
function showTab(t){document.querySelectorAll('.tabs button').forEach(x=>x.classList.toggle('on',x.dataset.t===t));
document.querySelectorAll('.mo').forEach(m=>m.classList.toggle('on',m.id===t));if($('audioBar'))$('audioBar').style.display=(t==='exp')?'':'none';stopA();
if(t==='ms')mshow();}
document.querySelectorAll('.tabs button').forEach(b=>b.onclick=()=>showTab(b.dataset.t));
// ---- audio
let cur=null,curBtn=null,curSeg=0,playAll=false,rate=1;
const segs=[...document.querySelectorAll('.play')].map(b=>parseInt(b.dataset.seg)).filter(n=>AUDIO[String(n)]).sort((a,b)=>a-b);
document.querySelectorAll('.play').forEach(b=>{if(!AUDIO[b.dataset.seg])b.remove();});
if(!segs.length&&$('playAll'))$('playAll').style.display='none';
document.querySelectorAll('.spd').forEach(b=>b.onclick=()=>{document.querySelectorAll('.spd').forEach(x=>x.classList.remove('on'));b.classList.add('on');rate=parseFloat(b.dataset.s);if(cur)cur.playbackRate=rate;});
function stopA(){if(cur){cur.pause();cur=null}if(curBtn){curBtn.textContent='تشغيل';curBtn=null}playAll=false;if($('playAll'))$('playAll').textContent='▶▶';}
function playSeg(n,btn){
if(!AUDIO[String(n)])return;
if(cur&&curSeg===n){stopA();return}
{const pa=playAll;stopA();playAll=pa;if(pa&&$('playAll'))$('playAll').textContent='⏸';}
cur=new Audio('data:audio/mpeg;base64,'+AUDIO[String(n)]);cur.playbackRate=rate;curSeg=n;curBtn=btn;if(btn)btn.textContent='⏸';
cur.onended=()=>{if(curBtn)curBtn.textContent='تشغيل';
const nx=segs.find(x=>x>n);
if(playAll&&nx){playSeg(nx,document.querySelector('.play[data-seg="'+nx+'"]'));}
else if(playAll){stopA();}else{cur=null;curBtn=null;}};
cur.play();}
document.querySelectorAll('.play').forEach(b=>b.onclick=()=>playSeg(parseInt(b.dataset.seg),b));
if($('playAll'))$('playAll').onclick=()=>{if(playAll||cur){stopA();return}if(!segs.length)return;playAll=true;$('playAll').textContent='⏸';playSeg(segs[0],document.querySelector('.play[data-seg="'+segs[0]+'"]'));};
// ---- sections: done buttons + progress
const cards=[...document.querySelectorAll('#exp .card')];
let done=jget('done',{});
cards.forEach((c,i)=>{const h=c.querySelector('h2');const b=document.createElement('button');b.className='donebtn';b.textContent='خلصت القسم';
b.onclick=()=>{done[i]=!done[i];jset('done',done);paint()};h.appendChild(b);c._b=b;c.dataset.i=i;});
function paint(){let n=0;cards.forEach((c,i)=>{const d=!!done[i];if(d)n++;c.classList.toggle('isdone',d);c._b.classList.toggle('on',d);c._b.textContent=d?'تم':'خلصت القسم'});
$('pgSec').textContent='الشرح: \u2066'+n+' / '+cards.length+'\u2069';
const fs=jget('flash',{});const kc=Object.values(fs).filter(x=>x==='k').length;$('pgFc').textContent='كروت: \u2066'+kc+' / '+FC.length+'\u2069';
const best=jget('best',0);$('pgQz').textContent='أفضل كويز: '+best+'%';
$('pgBar').style.width=Math.round(((n/cards.length)+(kc/FC.length)+(best/100))/3*100)+'%';}
// ---- search
const srch=$('srch');let orig=new Map();
function clearMarks(el){el.querySelectorAll('mark').forEach(m=>{m.replaceWith(document.createTextNode(m.textContent))});el.normalize();}
function markIn(el,q){const w=document.createTreeWalker(el,NodeFilter.SHOW_TEXT,{acceptNode:n=>n.parentElement.closest('script,style,button,svg')?NodeFilter.FILTER_REJECT:NodeFilter.FILTER_ACCEPT});
const nodes=[];while(w.nextNode())nodes.push(w.currentNode);let cnt=0;const lq=q.toLowerCase();
nodes.forEach(n=>{const t=n.nodeValue;const i=t.toLowerCase().indexOf(lq);if(i<0)return;cnt++;const f=document.createDocumentFragment();
f.append(t.slice(0,i));const m=document.createElement('mark');m.textContent=t.slice(i,i+q.length);f.append(m,t.slice(i+q.length));n.replaceWith(f);});return cnt;}
if(srch)srch.oninput=()=>{const q=srch.value.trim();const groups=[...document.querySelectorAll('#exp .card')];
groups.forEach(g=>{clearMarks(g);g.style.display=''});
if(!q){$('srchN').textContent='';return}
let tot=0,firstTab=null;
groups.forEach(g=>{const c=markIn(g,q);tot+=c;if(!c)g.style.display='none';else if(!firstTab)firstTab=g.closest('.mo').id;});
$('srchN').textContent=tot?tot+' نتيجة':'مفيش نتائج';
const active=document.querySelector('.mo.on').id;
if(tot&&!['exp','cmp','kn'].includes(active))showTab(firstTab);};
// ---- calculator
function calc0(){const v=+$('cV').value,d=+$('cD').value,t=+$('cT').value;$('cR').textContent=(v>0&&t>0)?Math.floor(v*d/t)+' drop/min':'';}

// ---- flashcards
let fli=0,flip=false,revOnly=false,order=FC.map((c,i)=>i);
let fstate=jget('flash',{});
function fsave(){jset('flash',fstate);paint()}
function fdeck(){return revOnly?order.filter(i=>fstate[i]==='r'):order}
function fshow(){if(!$('fc'))return;const d=fdeck();
if(!d.length){$('fc').innerHTML='مفيش كروت هنا. غيّر الفلتر أو صفّر الكروت.';$('flPg').textContent='';$('flBar').style.width='0';return}
if(fli>=d.length)fli=0;const i=d[fli],c=FC[i];
$('fc').innerHTML='<div><span class="side">'+(flip?'الإجابة':'السؤال، دوس عشان تقلب')+'</span>'+c[flip?1:0]+'</div>';
$('flPg').textContent=(fli+1)+' / '+d.length+(fstate[i]==='k'?'  (عرفتها)':fstate[i]==='r'?'  (راجعني)':'');
$('flBar').style.width=((fli+1)/d.length*100)+'%';}
if($('fc')){$('fc').onclick=()=>{flip=!flip;fshow()};
$('flNext').onclick=()=>{fli++;flip=false;fshow()};
$('flPrev').onclick=()=>{if(fli>0)fli--;flip=false;fshow()};
$('flKnow').onclick=()=>{const d=fdeck();if(!d.length)return;fstate[d[fli]]='k';fsave();fli++;flip=false;fshow()};
$('flRev').onclick=()=>{const d=fdeck();if(!d.length)return;fstate[d[fli]]='r';fsave();fli++;flip=false;fshow()};
$('flRevOnly').onclick=e=>{revOnly=!revOnly;e.target.classList.toggle('on',revOnly);fli=0;flip=false;fshow()};
$('flShuf').onclick=()=>{for(let i=order.length-1;i>0;i--){const j=Math.floor(Math.random()*(i+1));[order[i],order[j]]=[order[j],order[i]]}fli=0;flip=false;fshow()};
$('flReset').onclick=()=>{fstate={};fsave();fli=0;flip=false;fshow()};
fshow();}
// ---- quiz with spaced repetition of mistakes
const DAY=86400000,STEPS=[0,1*DAY,3*DAY,7*DAY];
let sr=jget('sr',{});           // {qid:{lv,due}}
function srSave(){jset('sr',sr);paint()}
let mode='all',list=[],qi=0,qScore=0,qDone=false;
function build(m){mode=m;qi=0;qScore=0;
if(m==='all')list=QZ.map((q,i)=>i);
else if(m==='case')list=QZ.map((q,i)=>i).filter(i=>QZ[i].c);
else if(m==='rand'){const a=QZ.map((q,i)=>i);for(let i=a.length-1;i>0;i--){const j=Math.floor(Math.random()*(i+1));[a[i],a[j]]=[a[j],a[i]]}list=a.slice(0,10)}
else list=Object.keys(sr).filter(k=>sr[k].due<=Date.now()).map(Number);
document.querySelectorAll('.modes button').forEach(b=>b.classList.toggle('on',b.dataset.m===m));qshow();}
document.querySelectorAll('.modes button').forEach(b=>b.onclick=()=>build(b.dataset.m));
function qshow(){qDone=false;const box=$('qbox');
if(!list.length){box.innerHTML='<div class="empty">'+(mode==='due'?'مفيش غلطات مستحقة للمراجعة دلوقتي. جامد.':'مفيش أسئلة هنا.')+'</div>';$('qPg').textContent='';$('qBar').style.width='0';return}
if(qi>=list.length){const pct=Math.round(qScore/list.length*100);
if(mode==='all')jset('best',Math.max(jget('best',0),pct));paint();
box.innerHTML='<div class="q result"><div class="score">'+qScore+' / '+list.length+'</div><p style="margin:10px 0;color:var(--mut)">'+(pct===100?'ممتاز، كله صح.':pct>=80?'قريب من الكامل، راجع الغلطات في دفتر الغلطات.':'راجع الشرح وبعدين حاول تاني.')+'</p><button class="clr" style="color:var(--gold);border-color:var(--gold)" onclick="build(mode)">إعادة</button></div>';
$('qPg').textContent='';$('qBar').style.width='100%';return}
const id=list[qi],q=QZ[id];
let h='<div class="q">'+(q.c?'<div class="casebox"><b>حالة:</b> '+q.c+'</div>':'')+'<h3>'+(qi+1)+') '+q.q+'</h3>';
q.o.forEach((o,i)=>h+='<button class="opt" data-i="'+i+'">'+o+'</button>');
h+='<div class="why" id="why">'+q.w+'</div></div>';box.innerHTML=h;
$('qPg').textContent=(qi+1)+' / '+list.length;$('qBar').style.width=(qi/list.length*100)+'%';
box.querySelectorAll('.opt').forEach(b=>b.onclick=()=>{if(qDone)return;qDone=true;const i=+b.dataset.i;
box.querySelectorAll('.opt').forEach((x,xi)=>{x.disabled=true;if(xi===q.a)x.classList.add('correct')});
if(i===q.a){qScore++;tone(1);confetti();
if(sr[id]){sr[id].lv++;if(sr[id].lv>=STEPS.length)delete sr[id];else sr[id].due=Date.now()+STEPS[sr[id].lv]}}
else{b.classList.add('wrong');tone(0);sr[id]={lv:0,due:Date.now()+10*60000,ya:q.o[i]}}
srSave();$('why').classList.add('show');
const nav=document.createElement('div');nav.className='qnav';nav.innerHTML='<button>التالي</button>';
nav.firstChild.onclick=()=>{qi++;qshow()};box.appendChild(nav);
$('qBar').style.width=((qi+1)/list.length*100)+'%';});}
let AC=null;
function tone(ok){try{AC=AC||new (window.AudioContext||window.webkitAudioContext)();const o=AC.createOscillator(),g=AC.createGain();o.connect(g);g.connect(AC.destination);
if(ok){o.frequency.value=880;g.gain.setValueAtTime(.15,AC.currentTime);o.start();o.frequency.setValueAtTime(1320,AC.currentTime+.09);o.stop(AC.currentTime+.22);}
else{o.type='square';o.frequency.value=200;g.gain.setValueAtTime(.12,AC.currentTime);o.start();o.stop(AC.currentTime+.25);}}catch(e){}}
function confetti(){const cols=['#dfa84e','#3fbf7f','#e6c86a','#0e8a8a'];for(let i=0;i<26;i++){const s=document.createElement('div');const sz=6+Math.random()*8;s.style.cssText='position:fixed;top:-20px;left:'+(Math.random()*100)+'vw;width:'+sz+'px;height:'+sz+'px;z-index:99;pointer-events:none;border-radius:2px;background:'+cols[i%4]+';transition:transform 1.6s ease-in,opacity 1.6s';document.body.appendChild(s);requestAnimationFrame(()=>{s.style.transform='translateY(105vh) rotate('+(Math.random()*720-360)+'deg)';s.style.opacity='0';});setTimeout(()=>s.remove(),1700);}}
// ---- mistakes notebook
function dueTxt(x){const d=x.due-Date.now();if(d<=0)return 'مستحقة دلوقتي';const h=d/3600000;return h<24?'بعد '+Math.ceil(h)+' ساعة':'بعد '+Math.ceil(h/24)+' يوم'}
function mshow(){const ids=Object.keys(sr);const el=$('mlist');
if(!ids.length){el.innerHTML='<div class="empty">مفيش غلطات متسجلة. جامد.</div>';return}
const due=ids.filter(k=>sr[k].due<=Date.now()).length;
let h='<div class="toolbar"><button id="mrev">راجع المستحق ('+due+')</button></div>';
ids.sort((a,b)=>sr[a].due-sr[b].due).forEach(k=>{const q=QZ[k],x=sr[k];
h+='<div class="mi"><div class="qq">'+q.q+'<span class="badge">مستوى '+x.lv+' / 3</span><span class="badge">'+dueTxt(x)+'</span></div>'+(x.ya?'<div class="ya">إجابتك: '+x.ya+'</div>':'')+'<div class="ca">الصح: '+q.o[q.a]+'</div><div style="color:var(--mut)">'+q.w+'</div></div>';});
el.innerHTML=h+'<button class="clr" id="mclr">مسح الدفتر</button>';
$('mclr').onclick=()=>{sr={};srSave();mshow()};
$('mrev').onclick=()=>{showTab('qz');build('due')};}

// ---- home / drug pages navigation
const N=cards.length;let curI=-1;
function goSec(i,keep){if(!keep)stopA();curI=i;jset('cur',i);
cards.forEach((c,j)=>c.classList.toggle('cur',j===i));document.body.classList.toggle('ishome',i<0);
if(!keep)window.scrollTo({top:0});}
function openPage(i){showTab('exp');goSec(i);history.pushState({p:i},'')}
function goHome(){showTab('exp');goSec(-1)}
window.addEventListener('popstate',()=>goHome());
document.querySelectorAll('.tile').forEach(b=>b.onclick=()=>openPage(+b.dataset.i));
document.querySelectorAll('.back').forEach(b=>b.onclick=()=>{if(history.state&&history.state.p!=null)history.back();else goHome()});
const _paint=paint;paint=function(){_paint();document.querySelectorAll('.tile').forEach(t=>t.classList.toggle('dn',!!done[+t.dataset.i]))};
const _si=srch?srch.oninput:null;if(srch)srch.oninput=()=>{document.body.classList.toggle('sq',!!srch.value.trim());_si();};
const _ps=playSeg;playSeg=function(n,btn){const c=document.querySelector('.play[data-seg="'+n+'"]');if(c){const i=cards.indexOf(c.closest('.card'));if(i>=0&&i!==curI)goSec(i,true);}_ps(n,btn)};
document.querySelectorAll('.play').forEach(b=>b.onclick=()=>playSeg(parseInt(b.dataset.seg),b));
if($('playAll'))$('playAll').onclick=()=>{if(playAll||cur){stopA();return}const mine=curI>=0?cards[curI].querySelector('.play'):null;const first=mine?parseInt(mine.dataset.seg):segs[0];playAll=true;$('playAll').textContent='⏸';playSeg(first,document.querySelector('.play[data-seg="'+first+'"]'));};
goSec(-1,true);

// ---- floating glass bottom bar
const gb=document.createElement('div');gb.className='gbar';gb.innerHTML='<div class="gscroll" id="gsc"></div>';document.body.appendChild(gb);
const gsc=$('gsc');const _T=Object.fromEntries([...document.querySelectorAll('.tabs button')].map(b=>[b.dataset.t,b.textContent.trim()]));const TABS=['exp','fl','qz','ms'].map(t=>[t,_T[t]]);
TABS.forEach(([t,l])=>{const b=document.createElement('button');b.className='gi tb';b.dataset.t=t;b.textContent=l;b.onclick=()=>{showTab(t);if(t==='exp')goSec(-1);window.scrollTo({top:0,behavior:'smooth'})};gsc.appendChild(b)});
[['search','بحث']].forEach(([k,l])=>{const b=document.createElement('button');b.className='gi ac';b.textContent=l;
b.onclick=()=>{if(k==='search'){showTab('exp');window.scrollTo({top:0,behavior:'smooth'});document.querySelector('.srch').classList.add('on');srch.focus();}else{showTab('exp');goSec(N-1,true);const e=$('cR');if(e)e.closest('.calc').scrollIntoView({behavior:'smooth',block:'center'});}};gsc.appendChild(b)});
function gPaint(){const _mo=document.querySelector('.mo.on');if(!_mo)return;const act=_mo.id;gsc.querySelectorAll('.tb').forEach(b=>b.classList.toggle('on',b.dataset.t===act));
const on=gsc.querySelector('.gi.on');if(on){const l=on.offsetLeft-gsc.clientWidth/2+on.clientWidth/2;gsc.scrollTo({left:l,behavior:'smooth'})}}
const _st=showTab;showTab=function(t){_st(t);gPaint()};
const _gs=goSec;goSec=function(i,k){_gs(i,k);gPaint()};
const _pp=paint;paint=function(){_pp();gPaint()};
gPaint();
paint();build('all');

(function(){const t=document.getElementById("tg"),b=document.querySelector(".bknav");if(t&&b)b.appendChild(t)})();
(function(){
  const IC={
    syr:'<path d="M3 21l4-4"/><path d="M7 17l-1.5-1.5 9.5-9.5 3 3-9.5 9.5z"/><path d="M13 8l3 3M17 4l3 3M15 6l3 3"/>',
    vial:'<path d="M9 3h6M10 3v3M14 3v3"/><path d="M8.5 6h7v13a2 2 0 0 1-2 2h-3a2 2 0 0 1-2-2z"/><path d="M8.5 12h7"/>',
    pen:'<rect x="8.5" y="2" width="7" height="5" rx="1"/><path d="M7.5 7h9v12l-4.5 3-4.5-3z"/><path d="M10 11h4M10 14h4"/>',
    drop:'<path d="M12 3c3 4 6 7 6 11a6 6 0 0 1-12 0c0-4 3-7 6-11z"/>',
    clot:'<circle cx="12" cy="12" r="8.5" stroke-dasharray="3 3"/><circle cx="12" cy="12" r="3.2"/>',
    book:'<path d="M4 19.5A2.5 2.5 0 0 1 6.5 17H20"/><path d="M6.5 2H20v20H6.5A2.5 2.5 0 0 1 4 19.5v-15A2.5 2.5 0 0 1 6.5 2z"/>'
  };
  document.querySelectorAll('#home .tile').forEach(t=>{
    if(t.querySelector('.ti')) return;
    const k=t.dataset.ico||'vial';
    const s=document.createElement('span');
    s.className='ti';
    s.innerHTML='<svg class="ic" width="32" height="32" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round">'+(IC[k]||IC.vial)+'</svg>';
    t.insertBefore(s,t.firstChild);
  });
})();
