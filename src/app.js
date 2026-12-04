const KX=el=>{if(typeof renderMathInElement=='function')renderMathInElement(el,{delimiters:[{left:'$$',right:'$$',display:true},{left:'$',right:'$',display:false}],throwOnError:false,strict:'ignore'})};
const $=id=>document.getElementById(id);
const PART={a:'Amplifiers',c:'CMOS'},SRCN={class:'In class',slides:'Slides',hw:'Homework',prev:'Previous final',extra:'Extra (not from class)'},PRS={new:'Not started',rev:'Review',got:'Got it'};
let ORIG=false;try{ORIG=!!localStorage.forig}catch(e){}
const FTG=()=>`<button class="ftg" type="button" aria-pressed="${ORIG}" title="Switch every figure between the redrawn version and the original slide, board or notes image">${ORIG?'◧ Redrawn':'◨ Original'}</button>`;
const fig=(k,cap)=>`<figure class="ph${FIG[k]?'':' only'}${IMG[k]?'':' noorig'}">${FIG[k]&&IMG[k]?FTG():''}<span class="fst" hidden></span>${SVG(k)}${IMG[k]?`<img class="orig" src="${IMG[k]}" alt="original image">`:''}${cap?`<figcaption>${cap}</figcaption>`:''}</figure>`;

document.querySelectorAll('figure[data-f]').forEach(f=>{const k=f.dataset.f;f.insertAdjacentHTML('afterbegin',(FIG[k]?FTG():'')+SVG(k)+`<img class="orig" src="${IMG[k]}" alt="original image">`);if(!FIG[k])f.classList.add('only')});
function setOrig(o){ORIG=o;document.body.classList.toggle('orig',o);document.querySelectorAll('.ftg').forEach(b=>{b.textContent=o?'◧ Redrawn':'◨ Original';b.setAttribute('aria-pressed',o)});try{localStorage.forig=o?1:''}catch(e){}}
setOrig(ORIG);
document.addEventListener('click',e=>{const b=e.target.closest('.ftg');if(!b)return;const f=b.closest('figure'),y=f.getBoundingClientRect().top;setOrig(!ORIG);scrollBy(0,f.getBoundingClientRect().top-y)});
/* tabs */
const tabs=[...document.querySelectorAll('.tabs button')];
function showTab(t){tabs.forEach(b=>b.classList.toggle('on',b.dataset.t==t));document.querySelectorAll('.tab').forEach(x=>x.hidden=x.id!=t);scrollTo(0,0)}
tabs.forEach(b=>b.onclick=()=>showTab(b.dataset.t));

/* progress + filters */
let PR={};try{PR=JSON.parse(localStorage.fprog||'{}')}catch(e){}
const prSav=()=>{try{localStorage.fprog=JSON.stringify(PR)}catch(e){}},prI=k=>PR[k]=='got'?'✓ ':PR[k]=='rev'?'↻ ':'';
const TAGS=[...new Set(QS.flatMap(q=>q.tags))];
let FS={st:new Set(Object.keys(PRS)),part:new Set(['a','c']),src:new Set(Object.keys(SRCN)),tag:new Set(TAGS)},QM='p',QI=0,QL=[],SS=0,QN=0,QK='',SH=0,ORD=[];
try{const o=JSON.parse(localStorage.fqv||'null');if(o){FS={st:new Set(o.st),part:new Set(o.part),src:new Set(o.src),tag:new Set(o.tag.filter(t=>TAGS.includes(t)))};QM=o.m||'p';QK=o.k||''}}catch(e){}
const sav=()=>{try{localStorage.fqv=JSON.stringify({st:[...FS.st],part:[...FS.part],src:[...FS.src],tag:[...FS.tag],m:QM,k:QL[QI]&&QL[QI].k})}catch(e){}};
const ckb=(g,v,l,on)=>`<label class="ck"><input type="checkbox" data-g="${g}" value="${v}"${on?' checked':''}>${l}</label>`;
const ALL={st:Object.keys(PRS),part:['a','c'],src:Object.keys(SRCN),tag:TAGS};
function bar(){const fs=(g,lg,lab)=>`<fieldset${g=='tag'?' class="ft"':''}><legend>${lg}</legend>${ckb(g,'*','All',FS[g].size==ALL[g].length)}${ALL[g].map(v=>ckb(g,v,lab(v),FS[g].has(v))).join('')}${g=='st'?'<span class="prc" id="prc"></span>':''}</fieldset>`;
 $('qbar').innerHTML=fs('part','Part',v=>PART[v])+fs('src','Source',v=>SRCN[v])+fs('st','Progress',v=>(v=='got'?'✓ ':v=='rev'?'↻ ':'')+PRS[v])+fs('tag','Topic',v=>v)+'<span class="qcount" id="qcount"></span>'}
$('qbar').addEventListener('change',e=>{const i=e.target,g=i.dataset.g,v=i.value;if(!g)return;if(v=='*')ALL[g].forEach(x=>i.checked?FS[g].add(x):FS[g].delete(x));else i.checked?FS[g].add(v):FS[g].delete(v);bar();filt()});
function prSum(){const g=QS.filter(q=>PR[q.k]=='got').length,r=QS.filter(q=>PR[q.k]=='rev').length,e=$('prc');if(e)e.textContent=`${g} ✓ got it · ${r} ↻ review · ${QS.length-g-r} not started`;$('qfp').style.width=(g/QS.length*100)+'%';$('qfn').textContent='✓ '+g+' / '+QS.length;document.querySelectorAll('#qsel optgroup').forEach(o=>{const p=o.dataset.p,a=QS.filter(q=>q.part==p);o.label=PART[p]+' · ✓ '+a.filter(q=>PR[q.k]=='got').length+' / '+a.length})}
function filt(){prSum();const cur=QL[QI]&&QL[QI].k;QL=QS.filter(q=>FS.st.has(PR[q.k]||'new')&&FS.part.has(q.part)&&FS.src.has(q.src)&&q.tags.some(t=>FS.tag.has(t)));
 const j=QL.findIndex(q=>q.k==(cur||QK));QI=j<0?0:j;mkord();
 $('qcount').textContent=QL.length+' question'+(QL.length==1?'':'s');$('qsum').textContent=QL.length+(QL.length==QS.length?'':' · filtered');
 $('qsel').innerHTML=['a','c'].map(p=>{const g=QL.map((q,i)=>[q,i]).filter(([q])=>q.part==p);return g.length?`<optgroup data-p="${p}" label="${PART[p]}">${g.map(([q,i])=>`<option value="${i}">${i+1}. ${prI(q.k)}${q.t} · ${SRCN[q.src]}</option>`).join('')}</optgroup>`:''}).join('');prSum();show()}
function mkord(){ORD=[...Array(QL.length).keys()];if(SH)for(let i=ORD.length-1;i>0;i--){const j=Math.floor(Math.random()*(i+1));[ORD[i],ORD[j]]=[ORD[j],ORD[i]]}}
function go2(d){const p=ORD.indexOf(QI)+d;if(p>=0&&p<ORD.length){QI=ORD[p];show()}}
function show(){const v=$('qv'),q=QL[QI];$('qsel').value=QI;const p=ORD.indexOf(QI);
 $('qprev').disabled=p<=0;$('qnext').disabled=p>=QL.length-1;$('qcnt').textContent=QL.length?(p+1)+' / '+QL.length:'0 / 0';
 document.querySelectorAll('#qmode button').forEach(b=>b.classList.toggle('on',b.dataset.m==QM));
 if(!q){v.innerHTML='<div class="qempty">No questions match these filters. Tick at least one box in each group.</div>';return}
 const k=q.k;QN=q.steps.length;
 v.innerHTML=`<header class="qh"><div class="tl"><h2><span class="qno">${QI+1}.</span> ${q.t}</h2><div class="pgb" role="group" aria-label="Your progress"><button data-p="got" class="${PR[k]=='got'?'on':''}">✓ Got it</button><button data-p="rev" class="${PR[k]=='rev'?'on':''}">↻ Review</button></div><div class="chips"><span class="c1">${PART[q.part]}</span><span>${SRCN[q.src]}</span>${q.tags.map(t=>`<span class="c2">${t}</span>`).join('')}<span class="c3">${q.ref}</span></div></div><div class="qtext">${q.q}</div></header>
 <div class="qb${q.img.length?'':' noimg'}">${q.img.length?`<div class="qd"><div class="in">${q.img.map(i=>fig(i)).join('')}<p class="qhint">← → keys step through · Shift + ← → change question</p></div></div>`:''}
 <div class="qs"><div class="qw"><p class="qpn" id="qpn">Practice: solve it on paper first, then press › to reveal one step at a time.</p><h3 class="qst">Solution</h3><ol class="qol">${q.steps.map((x,i)=>`<li data-i="${i+1}">${x}</li>`).join('')}</ol>
 <div class="qsn"><button id="sprev" aria-label="Previous step">‹</button><span id="scnt"></span><button id="snext" aria-label="Next step">›</button></div>
 <div class="ans"><b>Final answer</b>${q.a}</div>${q.watch?`<div class="mst"><b>⚠ Watch out</b><ul>${q.watch.map(x=>`<li>${x}</li>`).join('')}</ul></div>`:''}<button class="qrev" id="qrev">Reveal full solution</button></div></div></div>`;
 KX(v);
 PIN=0;v.querySelectorAll('.qol li').forEach(li=>{li.onclick=()=>{if(QM!='s')return;const i=+li.dataset.i;PIN=PIN==i?0:i;v.querySelectorAll('.qol li').forEach(x=>x.classList.toggle('cur',+x.dataset.i==PIN));hl(PIN)};li.onmouseenter=()=>{if(QM=='s')hl(+li.dataset.i)}});
 v.querySelector('.qol').onmouseleave=()=>{if(QM=='s')hl(PIN)};
 $('sprev').onclick=()=>stepTo(SS-1);$('snext').onclick=()=>stepTo(SS+1);$('qrev').onclick=()=>stepTo(QN);
 v.querySelectorAll('.pgb button').forEach(b=>b.onclick=()=>{const p=b.dataset.p;if(PR[k]==p)delete PR[k];else PR[k]=p;prSav();v.querySelectorAll('.pgb button').forEach(x=>x.classList.toggle('on',PR[k]==x.dataset.p));const o=document.querySelector('#qsel option[value="'+QI+'"]');if(o)o.textContent=(QI+1)+'. '+prI(k)+q.t+' · '+SRCN[q.src];prSum()});
 stepTo(QM=='s'?QN:0);sav()}
function hl(i){const v=$('qv'),q=QL[QI];if(!q)return;const figs=[...v.querySelectorAll('.qd figure.ph')];
 figs.forEach(f=>{f.classList.remove('fdim');const st=f.querySelector('.fst');if(st)st.hidden=true;const sv=f.querySelector('svg.dg');if(sv){sv.classList.remove('hl');sv.querySelectorAll('[data-s]').forEach(g=>g.classList.remove('nw','dm'))}});
 const sp=q.fs&&i>0?q.fs[i-1]:null;if(sp==null)return;let fi=0,ids=sp;const m=/^(\d+):(.*)$/.exec(sp);if(m){fi=+m[1];ids=m[2]}
 ids=ids.trim().split(/\s+/).filter(Boolean);if(!ids.length||!figs[fi])return;
 if(figs.length>1)figs.forEach((f,j)=>{if(j!=fi)f.classList.add('fdim')});
 const f=figs[fi],sv=f.querySelector('svg.dg');if(!sv)return;sv.classList.add('hl');const st=f.querySelector('.fst');if(st){st.textContent='Step '+i;st.hidden=false}
 ids.forEach(id=>sv.querySelectorAll(`[data-s="${CSS.escape(id)}"]`).forEach(g=>g.classList.add('nw')));
 sv.querySelectorAll('[data-s]').forEach(g=>{if(!g.classList.contains('nw')&&!g.querySelector('.nw')&&!g.closest('.nw'))g.classList.add('dm')});
 if(figs.length>1&&matchMedia('(min-width:900px)').matches){const qd=v.querySelector('.qd');if(qd){const r=f.getBoundingClientRect();if(r.top<70||r.bottom>innerHeight)f.scrollIntoView({block:'nearest',behavior:'smooth'})}}}
let PIN=0;
function stepTo(s){const v=$('qv'),q=QL[QI];if(!q)return;SS=Math.max(0,Math.min(QN,s));const p=QM=='p',done=SS>=QN;
 v.querySelectorAll('.qol li').forEach((li,j)=>{li.hidden=p&&j>=SS;li.classList.toggle('cur',p&&j==SS-1);li.classList.toggle('past',p&&j<SS-1)});
 v.querySelectorAll('.ans,.mst').forEach(x=>x.hidden=p&&!done);$('qpn').hidden=!p||SS>0;$('qrev').hidden=!p||done;v.querySelector('.qst').hidden=p&&SS==0;
 v.querySelector('.qsn').hidden=!p;$('scnt').textContent=SS==0?'Start · '+QN+' steps':'Step '+SS+' of '+QN;$('sprev').disabled=SS==0;$('snext').disabled=done;
 hl(p?SS:PIN);const c=v.querySelector('.qol li.cur');if(c&&SS>0)c.scrollIntoView({block:'nearest',behavior:'smooth'})}
$('qsel').onchange=e=>{QI=+e.target.value;show()};
$('qprev').onclick=()=>go2(-1);$('qnext').onclick=()=>go2(1);
$('qshuf').onclick=e=>{SH=!SH;e.currentTarget.classList.toggle('on',SH);e.currentTarget.setAttribute('aria-pressed',SH);mkord();if(SH&&QL.length){QI=ORD[0]}show()};
document.querySelectorAll('#qmode button').forEach(b=>b.onclick=()=>{QM=b.dataset.m;show()});
document.addEventListener('keydown',e=>{if($('t2').hidden||/INPUT|SELECT|TEXTAREA/.test(e.target.tagName)||e.ctrlKey||e.metaKey||e.altKey)return;
 if(e.key=='ArrowRight'||e.key=='ArrowLeft'){const d=e.key=='ArrowRight'?1:-1;if(e.shiftKey)go2(d);else if(QM=='p')stepTo(SS+d);e.preventDefault()}});
function openQ(k){FS={st:new Set(ALL.st),part:new Set(ALL.part),src:new Set(ALL.src),tag:new Set(ALL.tag)};SH=0;$('qshuf').classList.remove('on');bar();QL=[];QK=k;filt();showTab('t2')}
document.querySelectorAll('a.ql').forEach(a=>a.onclick=e=>{e.preventDefault();openQ(a.dataset.q)});

/* theme */
const R=document.documentElement,tg=$('tg'),sm=t=>{R.dataset.theme=t;tg.innerHTML=t=='dark'?'<span>☀</span><span class="tgl"> Light mode</span>':'<span>☾</span><span class="tgl"> Dark mode</span>';try{localStorage.theme=t}catch(e){}};
let m0;try{m0=localStorage.theme}catch(e){}sm(m0||(matchMedia('(prefers-color-scheme:dark)').matches?'dark':'light'));tg.onclick=()=>sm(R.dataset.theme=='dark'?'light':'dark');
/* progress bar */
{const pgb=$('pg');addEventListener('scroll',()=>{const h=document.documentElement;pgb.style.width=Math.min(100,h.scrollTop/(h.scrollHeight-h.clientHeight||1)*100)+'%'},{passive:true})}
/* equation drawer */
{const eq=$('eq'),tb=$('eqtab'),set=o=>{eq.classList.toggle('open',o);document.body.classList.toggle('eqo',o);tb.setAttribute('aria-expanded',o);eq.setAttribute('aria-hidden',!o)};
 tb.onclick=()=>set(true);eq.querySelector('.eqx').onclick=()=>set(false);
 document.addEventListener('keydown',e=>{if(e.key=='Escape'&&eq.classList.contains('open'))set(false);else if((e.key=='e'||e.key=='E')&&!e.ctrlKey&&!e.metaKey&&!e.altKey&&!/INPUT|SELECT|TEXTAREA/.test(e.target.tagName))set(!eq.classList.contains('open'))})}
/* offline: download or install (only on the hosted GitHub version) */
{const W=$('offw'),B=$('offb'),Mn=$('offm'),http=/^https?:/.test(location.protocol),top=(()=>{try{return window.top===window}catch(e){return false}})(),ios=/iphone|ipad|ipod/i.test(navigator.userAgent)||(navigator.platform=='MacIntel'&&navigator.maxTouchPoints>1),standalone=matchMedia('(display-mode: standalone)').matches||navigator.standalone;let dp=null;
 if(http&&top&&!standalone)W.hidden=false;
 const close=()=>{Mn.hidden=true;B.setAttribute('aria-expanded',false)};
 B.onclick=e=>{e.stopPropagation();Mn.hidden=!Mn.hidden;B.setAttribute('aria-expanded',!Mn.hidden)};
 document.addEventListener('click',e=>{if(!W.contains(e.target))close()});
 $('offdl').onclick=async()=>{try{const r=await fetch(location.pathname.endsWith('/')?location.pathname+'index.html':location.pathname,{cache:'no-cache'});const t=await r.text();const a=document.createElement('a');a.href=URL.createObjectURL(new Blob([t],{type:'text/html'}));a.download='ELE241_Final_Study_Guide.html';document.body.append(a);a.click();setTimeout(()=>{URL.revokeObjectURL(a.href);a.remove()},1000)}catch(e){$('offins').textContent='Download failed. Use your browser menu: Save page as.'}close()};
 addEventListener('beforeinstallprompt',e=>{e.preventDefault();dp=e});
 $('offin').onclick=async()=>{if(dp){dp.prompt();await dp.userChoice;dp=null;close()}else if(ios){$('offins').innerHTML='In Safari tap <b>Share</b>, then <b>Add to Home Screen</b>.'}else{$('offins').innerHTML='Use your browser menu: <b>Install app</b> or <b>Add to Home screen</b>.'}};
 if(http&&top&&'serviceWorker' in navigator){navigator.serviceWorker.register('sw.js').then(()=>navigator.serviceWorker.ready).then(()=>{$('offok').hidden=false}).catch(()=>{})}}

bar();showTab('t2');filt();KX($('t1'));KX($('t3'));KX($('t4'));KX($('eq'));
