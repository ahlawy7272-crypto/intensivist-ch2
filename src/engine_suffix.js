const au=new Audio();au.preload='auto';
const S={};let curK=null,raf=0,lastTouch=0;
['touchstart','wheel','pointerdown'].forEach(e=>addEventListener(e,()=>{lastTouch=Date.now()},{passive:true}));
function lab(k){const o=S[k];const b=o.btn;
 const idl=k.startsWith('dc')?'▶':(k.startsWith('sm')?'▶':(/^g\d$/.test(k)?'▶':'▶'));b.textContent=o.st==='play'?(o.rate>1?'⏸ ×1.5':'⏸'):(o.st==='pause'?'▶':idl);
 b.classList.toggle('on',o.st==='play');o.wrap.classList.toggle('act',o.st!=='idle');
 if(o.cap)o.cap.classList.toggle('show',o.st!=='idle')}
function follow(k,i){const o=S[k];const sp=o.spans[i]&&o.spans[i][0];if(!sp||Date.now()-lastTouch<4000)return;
 const r=sp.getBoundingClientRect();if(r.top<90||r.bottom>innerHeight-130)sp.scrollIntoView({block:'center',behavior:'smooth'})}
function hl(k,i,fl){const o=S[k];if(o.cur===i)return;if(o.cur!=null&&o.spans[o.cur])o.spans[o.cur].forEach(x=>x.classList.remove('wc'));
 o.cur=i;if(i!=null&&o.spans[i]){o.spans[i].forEach(x=>x.classList.add('wc'));if(fl)follow(k,i)}}
function idx(o,t){const a=o.times;let lo=0,hi=a.length-1,r=0;while(lo<=hi){const m=(lo+hi)>>1;if(a[m]<=t+0.02){r=m;lo=m+1}else hi=m-1}return r}
function tick(){raf=0;if(!curK)return;const o=S[curK];if(o.st!=='play')return;o.t=au.currentTime;hl(curK,idx(o,o.t),true);raf=requestAnimationFrame(tick)}
function pauseCur(){if(!curK)return;const o=S[curK];if(o.st==='play'){o.t=au.currentTime;o.st='pause';au.pause();lab(curK)}}
function start(k,t,rate){
 try{stopA()}catch(e){}
 if(curK&&curK!==k)pauseCur();
 const o=S[k];curK=k;o.rate=rate;o.t=t;o.st='play';
 const go=()=>{try{au.currentTime=t}catch(e){};au.playbackRate=rate;const p=au.play();if(p&&p.catch)p.catch(()=>{})};
 if(au.dataset.k!==k){au.dataset.k=k;au.src=A[k];au.addEventListener('loadedmetadata',function f(){au.removeEventListener('loadedmetadata',f);go()});au.load()}else go();
 hl(k,idx(o,t),true);lab(k);if(!raf)raf=requestAnimationFrame(tick)}
au.addEventListener('ended',()=>{if(!curK)return;const o=S[curK];o.st='idle';o.t=0;o.sel=null;hl(curK,null);o.spans.forEach(a=>a.forEach(x=>x.classList.remove('ws')));lab(curK);curK=null});
function setSel(k,i){const o=S[k];o.spans.forEach(a=>a.forEach(x=>x.classList.remove('ws')));o.sel=i;o.spans[i].forEach(x=>x.classList.add('ws'))}
function prep(root){root.querySelectorAll('td,th,li,br').forEach(x=>{if(x.dataset.pp)return;x.dataset.pp=1;if(x.tagName==='BR')x.insertAdjacentText('afterend',' ');else x.appendChild(document.createTextNode(' '))})}
function wrapWords(root){
 const spans=[];let open=false;
 const w=document.createTreeWalker(root,NodeFilter.SHOW_TEXT,{acceptNode:n=>(n.parentNode.closest&&n.parentNode.closest('.bgc'))?NodeFilter.FILTER_REJECT:NodeFilter.FILTER_ACCEPT});
 const nodes=[];while(w.nextNode())nodes.push(w.currentNode);
 nodes.forEach(n=>{const parts=n.nodeValue.split(/(\s+)/);const f=document.createDocumentFragment();
  parts.forEach(p=>{if(p==='')return;if(/^\s+$/.test(p)){open=false;f.appendChild(document.createTextNode(p));return}
   if(!open){spans.push([]);open=true}const sp=document.createElement('span');sp.className='wd';sp.textContent=p;spans[spans.length-1].push(sp);f.appendChild(sp)});
  n.parentNode.replaceChild(f,n)});
 return spans}
function mk(key,roots,cap){
 if(!A[key]||!TM[key])return null;
 const times=Array.isArray(TM[key])?TM[key]:TM[key].t;
 const wrap=document.createElement('span');wrap.className='bgc';
 const b=document.createElement('span');b.className='bgp';b.setAttribute('role','button');
 const r=document.createElement('span');r.className='bgp rs';r.textContent='⏮';r.title='من الأول';r.setAttribute('role','button');
 wrap.appendChild(b);wrap.appendChild(r);
 let spans=[];roots.forEach(x=>{prep(x);spans=spans.concat(wrapWords(x))});
 const o=S[key]={st:'idle',t:0,rate:1,sel:null,btn:b,rs:r,wrap,spans,times,cur:null,cap};
 spans.forEach((a,i)=>a.forEach(x=>x.addEventListener('click',e=>{e.stopPropagation();if(i>=times.length)return;setSel(key,i);if(o.st==='play'&&curK===key){au.currentTime=times[i];o.t=times[i]}else if(o.st==='pause'){o.t=times[i];hl(key,i)}})));
 let tm=null,fast=false;
 b.addEventListener('pointerdown',()=>{fast=false;tm=setTimeout(()=>{fast=true;act(1.5)},600)});
 b.addEventListener('pointerup',()=>{clearTimeout(tm);if(!fast)act(0)});
 b.addEventListener('pointerleave',()=>clearTimeout(tm));
 b.addEventListener('click',e=>{e.stopPropagation();e.preventDefault()});
 r.addEventListener('click',e=>{e.stopPropagation();e.preventDefault();o.sel=null;spans.forEach(a=>a.forEach(x=>x.classList.remove('ws')));start(key,0,o.rate)});
 function act(rate){
  if(o.st==='play'&&curK===key){if(rate){o.rate=rate;au.playbackRate=rate;lab(key);return}pauseCur();return}
  const t=o.sel!=null&&o.sel<times.length?times[o.sel]:o.t;
  if(o.sel!=null){o.sel=null;spans.forEach(a=>a.forEach(x=>x.classList.remove('ws')))}
  start(key,t,rate||(o.st==='pause'?o.rate:1))}
 lab(key);return wrap}

window.__q={S,hl,start,pauseCur,au,A,mk};
})();
