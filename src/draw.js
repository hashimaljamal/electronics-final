/* Circuit and graph drawings in the style of the midterm site. FIG[key] = [svgBody, width, height, title] */
const P=(d,c)=>`<path d="${d}"${c?` class="${c}"`:''}/>`,
X=(x,y,s,c='',a='start')=>`<text x="${x}" y="${y}" text-anchor="${a}" class="${c}">${s}</text>`,
D=(x,y)=>`<circle cx="${x}" cy="${y}" r="2.6" class="d"/>`,
GND=(x,y)=>P(`M${x} ${y}v6M${x-9} ${y+6}h18M${x-6} ${y+10}h12M${x-3} ${y+14}h6`),
TERM=(x,y,l,a='middle',dx=0,dy=-9)=>`<circle cx="${x}" cy="${y}" r="3.2"/>`+X(x+dx,y+dy,l,'',a),
OUT=(x,y,l)=>`<circle cx="${x}" cy="${y}" r="3.2"/>`+X(x+7,y+4,l,'ta');
function rv(x,y1,y2,l,lx=11){if(!l)return P(`M${x} ${y1}V${y2}`);const m=(y1+y2)/2;
 if(/^I/.test(l))return P(`M${x} ${y1}V${m-11}M${x} ${m+11}V${y2}M${x} ${m-6}V${m+2}`)+`<circle cx="${x}" cy="${m}" r="11"/>`+`<path d="M${x} ${m+7}l-4-7h8z" class="f"/>`+X(x+16,m+4,l);
 return P(`M${x} ${y1}V${m-12}l5 2-10 4 10 4-10 4 10 4-10 4 5 2V${y2}`)+X(lx>0?x+lx:x+lx,m+4,l,'',lx>0?'start':'end')}
function rh(x1,x2,y,l){const m=(x1+x2)/2;return P(`M${x1} ${y}H${m-12}l2 5 4-10 4 10 4-10 4 10 4-10 2 5H${x2}`)+(l?X(m,y-10,l,'','middle'):'')}
const CH=(x1,x2,y,l)=>{const m=(x1+x2)/2;return P(`M${x1} ${y}H${m-3}M${m-3} ${y-9}V${y+9}M${m+3} ${y-9}V${y+9}M${m+3} ${y}H${x2}`)+(l?X(m,y-13,l,'','middle'):'')},
CV=(x,y1,y2,l,lf)=>{const m=(y1+y2)/2;return P(`M${x} ${y1}V${m-3}M${x-9} ${m-3}H${x+9}M${x-9} ${m+3}H${x+9}M${x} ${m+3}V${y2}`)+(l?(lf?X(x-13,m+4,l,'','end'):X(x+13,m+4,l)):'')},
VAC=(x,y,l,la='end')=>`<circle cx="${x}" cy="${y}" r="11"/>`+P(`M${x-6} ${y}c2-6 4-6 6 0s4 6 6 0`)+(l?X(la=='end'?x-15:x+15,y+4,l,'',la):''),
BAT=(x,y,l)=>P(`M${x} ${y-14}V${y-3}M${x-9} ${y-3}H${x+9}M${x-5} ${y+3}H${x+5}M${x} ${y+3}V${y+14}`)+X(x-14,y+4,l,'','end')+X(x+11,y-5,'+','m'),
DEP=(x,y,l,dir=1)=>P(`M${x} ${y-12}L${x+10} ${y}L${x} ${y+12}L${x-10} ${y}Z`)+P(dir>0?`M${x} ${y-6}V${y+3}`:`M${x} ${y+6}V${y-3}`)+`<path d="${dir>0?`M${x} ${y+7}l-3.5-5h7z`:`M${x} ${y-7}l-3.5 5h7z`}" class="f"/>`+(l?X(x+14,y+4,l):''),
PM=(x,y,s)=>X(x,y,s,'m','middle'),
SW=(x,y1,y2,on)=>P(`M${x} ${y1}V${y1+8}`)+`<circle cx="${x}" cy="${y1+8}" r="2"/>`+P(on?`M${x} ${y1+10}L${x} ${y2-10}`:`M${x} ${y2-10}L${x-11} ${y1+12}`)+`<circle cx="${x}" cy="${y2-8}" r="2"/>`+P(`M${x} ${y2-6}V${y2}`),
ARd=(x,y1,y2,l)=>P(`M${x} ${y1}V${y2}`,'ar')+(l?X(x+6,(y1+y2)/2+4,l,'ta'):'');
/* transistor: gate lead starts at (x,y); s=+1 faces right (drain/source at x+30), s=-1 mirrored. lab = gate label or null */
function T(k,x,y,o={}){const s=o.s||1,u=k=='pmos',sx=v=>x+s*v;let r=P(`M${x} ${y}H${sx(6)}M${sx(6)} ${y-14}V${y+14}M${sx(11)} ${y-15}V${y-9}M${sx(11)} ${y-3}V${y+3}M${sx(11)} ${y+9}V${y+15}`);
 r+=u?P(`M${sx(30)} ${y-12}H${sx(19)}`,'ar')+P(`M${sx(19)} ${y-12}H${sx(11)}M${sx(11)} ${y+12}H${sx(30)}`):P(`M${sx(11)} ${y-12}H${sx(30)}M${sx(11)} ${y+12}H${sx(22)}`)+P(`M${sx(22)} ${y+12}H${sx(30)}`,'ar');
 if(o.g!==null)r+=X(x-s*4,y-5,o.g??'G','ta',s>0?'end':'start');
 if(o.ds!==false){const lb=u?['S','D']:['D','S'];r+=X(sx(35),y-6,lb[0],'m',s>0?'start':'end')+X(sx(35),y+18,lb[1],'m',s>0?'start':'end')}
 if(o.n)r+=X(sx(36),y+4,o.n,'',s>0?'start':'end');
 return r}

/* ---------- CMOS series/parallel networks ---------- */
const Gs=(id,c)=>`<g data-s="${id}">${c}</g>`;
const L=n=>typeof n=='string';
function sz(n){if(L(n))return{w:64,h:52};const c=n.c.map(sz);return n.t=='s'?{w:Math.max(...c.map(z=>z.w)),h:c.reduce((a,z)=>a+z.h,0)}:{w:c.reduce((a,z)=>a+z.w,0)+6*(c.length-1),h:Math.max(...c.map(z=>z.h))+16}}
/* returns {svg, top:[x,y], bot:[x,y]} for network n placed at (x0,y0) with height h */
function net(n,k,x0,y0,h){const z=sz(n);h=h||z.h;
 if(L(n)){const gx=x0+22,ym=y0+h/2,sp=gx+30;return{svg:Gs((k=='pmos'?'u':'d')+n,T(k,gx,ym,{g:n,ds:false})+P(`M${sp} ${y0}V${ym-12}M${sp} ${ym+12}V${y0+h}`)),top:[sp,y0],bot:[sp,y0+h]}}
 const c=n.c.map(sz);let svg='';
 if(n.t=='s'){let y=y0,prev=null,first=null,extra=(h-z.h)/c.length;
  n.c.forEach((m,i)=>{const r=net(m,k,x0,y,c[i].h+extra);svg+=r.svg;if(prev&&prev[0]!=r.top[0])svg+=P(`M${prev[0]} ${prev[1]}H${r.top[0]}`)+D(prev[0],prev[1])+D(r.top[0],r.top[1]);if(!first)first=r.top;prev=r.bot;y+=c[i].h+extra});
  return{svg,top:first,bot:prev}}
 let x=x0,tops=[],bots=[];n.c.forEach((m,i)=>{const r=net(m,k,x,y0+8,h-16);svg+=r.svg;tops.push(r.top);bots.push(r.bot);x+=c[i].w+6});
 const xs=tops.map(t=>t[0]),xb=bots.map(t=>t[0]);
 svg+=P(`M${Math.min(...xs)} ${y0+8}H${Math.max(...xs)}`)+tops.map(t=>P(`M${t[0]} ${y0+8}V${t[1]}`)).join('')+P(`M${Math.min(...xb)} ${y0+h-8}H${Math.max(...xb)}`);
 svg+=P(`M${xs[0]} ${y0}V${y0+8}M${xb[0]} ${y0+h-8}V${y0+h}`)+D(xs[0],y0+8)+D(xb[0],y0+h-8);
 return{svg,top:[xs[0],y0],bot:[xb[0],y0+h]}}
const s=(...c)=>({t:'s',c}),p=(...c)=>({t:'p',c});
/* full CMOS gate: PUN on top, PDN below. pun can be 'R' for a resistor load */
function gate(pun,pdn,o={}){const zu=pun=='R'?{w:40,h:70}:sz(pun),zd=sz(pdn),GW=Math.max(zu.w,zd.w)+90,top=34;let svg='';
 const u=pun=='R'?{svg:rv(50,top,top+70,o.r||'R'),top:[50,top],bot:[50,top+70]}:net(pun,'pmos',20,top,zu.h);
 const yo=top+zu.h+16,d=net(pdn,'nmos',20,yo+16,zd.h),xo=Math.max(u.bot[0],d.top[0]);
 svg+=Gs(pun=='R'?'r':'pun',u.svg)+Gs('pdn',d.svg)+TERM(u.top[0],top-6,o.vdd||'VDD','middle',0,-8)+P(`M${u.top[0]} ${top-3}V${top}`);
 svg+=P(`M${u.bot[0]} ${u.bot[1]}V${yo}H${xo}M${d.top[0]} ${yo}V${d.top[1]}`)+P(`M${Math.min(u.bot[0],d.top[0])} ${yo}H${GW-28}`)+D(xo,yo)+Gs('y',OUT(GW-25,yo,o.y||'Y'));
 svg+=P(`M${d.bot[0]} ${d.bot[1]}V${d.bot[1]+4}`)+GND(d.bot[0],d.bot[1]+4);
 return[svg,GW+10,d.bot[1]+26]}
/* single network with a dashed lead to Y, for PDN/PUN example figures */
function half(n,k,cap){const z=sz(n),top=28,r=net(n,k,10,top,z.h);let svg=Gs(k=='pmos'?'pun':'pdn',r.svg);
 if(k=='nmos'){svg+=P(`M${r.top[0]} ${top}V${top-18}`,'dash')+P(`M${r.top[0]} ${top}H${r.top[0]+0}`)+P(`M${r.top[0]} ${top-8}H${z.w+22}`)+D(r.top[0],top-8)+OUT(z.w+25,top-8,'Y')+GND(r.bot[0],r.bot[1])}
 else{svg+=TERM(r.top[0],top-4,'VDD','middle',0,-8)+P(`M${r.top[0]} ${r.bot[1]}V${r.bot[1]+18}`,'dash')+P(`M${r.bot[0]} ${r.bot[1]+8}H${z.w+22}`)+D(r.bot[0],r.bot[1]+8)+OUT(z.w+25,r.bot[1]+8,'Y')}
 return{svg,w:z.w+60,h:r.bot[1]+(k=='nmos'?24:30),cap}}
function row(items,gap=14){let x=0,h=Math.max(...items.map(i=>i.h)),svg='';items.forEach((i,j)=>{svg+=`<g data-s="i${j}" transform="translate(${x},0)">${i.svg}${i.cap?X(i.w/2-10,h+14,i.cap,'ta','middle'):''}</g>`;x+=i.w+gap});return[svg,x,h+(items.some(i=>i.cap)?20:0)]}
const G2=(a,cap)=>({svg:a[0],w:a[1],h:a[2],cap});

/* ---------- amplifier circuits ---------- */
/* common source. o: bias rs byp cc rl (default true), n = label overrides */
function csAmp(o={}){const n=Object.assign({sig:'vsig',rsig:'Rsig',c1:'CC1',c2:'CC2',r1:'RG1',r2:'RG2',rd:'RD',rs:'RS',cs:'CS',rl:'RL',vo:'vo'},o.n||{});
 const bias=o.bias!==false,rs=o.rs!==false,byp=o.byp!==false,cc=o.cc!==false,rl=o.rl!==false,yb=250,yg=140,x0=56,xg=bias?190:150,xt=xg+24,xd=xt+30,yo=yg-30,xo=xd+64;let r='';
 r+=Gs('sig',VAC(x0,180,n.sig)+P(`M${x0} 169V${yg}`)+rh(x0,cc?xg-56:xg,yg,n.rsig))+P(`M${x0} 191V${yb}`);
 if(cc)r+=Gs('cc1',CH(xg-56,xg,yg,n.c1));
 if(bias)r+=Gs('rg',rv(xg,34,yg,n.r1,-10)+rv(xg,yg,yb,n.r2,-10)+D(xg,yg))+P(`M${xg} 34H${xd}`)+D(xd,34);
 r+=Gs('q',P(`M${xg} ${yg}H${xt}`)+T('nmos',xt,yg,{ds:false}))+Gs('vdd',TERM(xd,24,n.vdd||'VDD','middle',0,-8))+P(`M${xd} 27V34`)+Gs('rd',rv(xd,34,yg-12,n.rd,-10))+D(xd,yo);
 r+=cc?Gs('cc2',CH(xd,xo,yo,n.c2)):P(`M${xd} ${yo}H${xo}`);
 if(rl)r+=Gs('rl',rv(xo,yo,yb,n.rl))+D(xo,yo);
 r+=Gs('out',P(`M${xo} ${yo}H${xo+26}`)+OUT(xo+29,yo,n.vo));
 let xr=rl?xo:xd;
 if(rs){r+=Gs('rs',rv(xd,yg+12,yb,n.rs,-10));if(byp){r+=Gs('cs',P(`M${xd} ${yg+40}H${xd+34}`)+D(xd,yg+40)+CV(xd+34,yg+40,yb,n.cs));xr=Math.max(xr,xd+34)}}else r+=P(`M${xd} ${yg+12}V${yb}`);
 r+=P(`M${x0} ${yb}H${xr}`)+GND((x0+xg)/2+10,yb);
 return[r,xo+70,yb+26]}
/* common gate. o.bias = class circuit with RG1, RG2, CG, C1, RS, C2, RL */
function cgAmp(o={}){const bias=!!o.bias,yb=260,yT=120,xt=bias?220:120,xd=xt+30,ys=190,xo=xd+64,yo=80;let r='';
 r+=TERM(xd,24,'VDD','middle',0,-8)+P(`M${xd} 27V34`)+Gs('rd',rv(xd,34,yT-12,'RD',-10))+D(xd,yo)+Gs('q',T('nmos',xt,yT,{ds:false}));
 r+=bias?Gs('c2',CH(xd,xo,yo,'C2'))+Gs('rl',rv(xo,yo,yb,'RL'))+D(xo,yo):P(`M${xd} ${yo}H${xo}`);
 r+=Gs('out',P(`M${xo} ${yo}H${xo+26}`)+OUT(xo+29,yo,'vo'))+P(`M${xd} ${yT+12}V${ys}`)+D(xd,ys);
 let xl;
 if(bias){r+=Gs('gate',P(`M${xt} ${yT}H70`)+D(110,yT)+D(70,yT)+rv(110,34,yT,'RG1')+rv(110,yT,yb,'RG2')+CV(70,yT,yb,'CG',1))+P(`M110 34H${xd}`)+D(xd,34);
  r+=Gs('rs',rv(xd,ys,yb,'RS',-10))+Gs('c1',CH(xd-50,xd,ys,'C1'))+Gs('sig',rh(150,xd-50,ys,'Rsig')+VAC(150,ys+30,'')+X(136,ys+34,'vsig','','end')+P(`M150 ${ys+19}V${ys}`))+P(`M150 ${ys+41}V${yb}`);xl=70}
 else{r+=Gs('gate',P(`M${xt} ${yT}H${xt-24}V${yT+24}`)+GND(xt-24,yT+24))+P(`M${xd} ${ys}V${yb}`)+Gs('sig',rh(56,xd,ys,'Rsig')+P(`M56 ${ys}V${ys+19}`)+VAC(56,ys+30,'vsig'))+P(`M56 ${ys+41}V${yb}`);xl=56}
 r+=P(`M${xl} ${yb}H${bias?xo:xd}`)+GND(bias?240:100,yb);
 return[r,xo+70,yb+26]}
/* common drain / source follower */
function cdAmp(o={}){const bias=!!o.bias,yb=250,yg=110,x0=56,xg=bias?190:150,xt=xg+24,xd=xt+30,ys=yg+60,xo=xd+64;let r='';
 r+=Gs('sig',VAC(x0,150,'vsig')+P(`M${x0} 139V${yg}`)+rh(x0,bias?xg-56:xg,yg,'Rsig'))+P(`M${x0} 161V${yb}`);
 if(bias)r+=Gs('c1',CH(xg-56,xg,yg,'C1'))+Gs('rg',rv(xg,34,yg,'RG1',-10)+rv(xg,yg,yb,'RG2',-10)+D(xg,yg))+P(`M${xg} 34H${xd}`)+D(xd,34);
 r+=Gs('q',P(`M${xg} ${yg}H${xt}`)+T('nmos',xt,yg,{ds:false}))+TERM(xd,24,'VDD','middle',0,-8)+P(`M${xd} 27V${yg-12}M${xd} ${yg+12}V${ys}`)+D(xd,ys);
 if(bias)r+=Gs('rs',rv(xd,ys,yb,'RS',-10))+Gs('c2',CH(xd,xo,ys,'C2'));else r+=P(`M${xd} ${ys}H${xo}`);
 r+=Gs('rl',rv(xo,ys,yb,'RL'))+D(xo,ys)+Gs('out',P(`M${xo} ${ys}H${xo+26}`)+OUT(xo+29,ys,'vo'))+P(`M${x0} ${yb}H${xo}`)+GND((x0+xg)/2+10,yb);
 return[r,xo+70,yb+26]}
/* small-signal blocks */
function piM(x,y,ro,lab=true){let r=Gs('gs',TERM(x,y,'G','middle',-10,4)+P(`M${x+3} ${y}H${x+16}`)+`<circle cx="${x+18}" cy="${y}" r="2.2"/>`+PM(x+18,y+20,'+')+X(x+14,y+44,'vgs')+PM(x+18,y+66,'−')+`<circle cx="${x+18}" cy="${y+86}" r="2.2"/>`);
 r+=P(`M${x+20} ${y+86}H${x+(ro?140:80)}M${x+70} ${y}H${x+(ro?155:95)}M${x+70} ${y}V${y+31}M${x+70} ${y+55}V${y+86}`)+Gs('dep',DEP(x+70,y+43,'gm·vgs'))+TERM(x+(ro?158:98),y,'D','start',8,4);
 if(ro)r+=Gs('ro',rv(x+140,y,y+86,'ro'))+D(x+140,y)+D(x+140,y+86);
 r+=D(x+70,y+86)+P(`M${x+70} ${y+86}V${y+110}`)+TERM(x+70,y+113,'S','middle',0,18);
 return r}
function tM(x,y,ro,lb='gm·vgs'){let r=TERM(x+50,y,'D','middle',0,-8)+P(`M${x+50} ${y+3}V${y+18}`)+D(x+50,y+18)+P(`M${x+50} ${y+18}V${y+30}`)+Gs('dep',DEP(x+50,y+42,lb))+P(`M${x+50} ${y+54}V${y+72}`)+D(x+50,y+72);
 r+=TERM(x,y+72,'G','middle',-10,4)+P(`M${x+3} ${y+72}H${x+50}`)+Gs('gm1',rv(x+50,y+72,y+128,'1/gm')+PM(x+40,y+90,'+')+X(x+36,y+104,'vgs','','end')+PM(x+40,y+122,'−'))+D(x+50,y+128);
 if(ro)r+=Gs('ro',P(`M${x+50} ${y+18}H${x+118}M${x+50} ${y+128}H${x+118}`)+rv(x+118,y+18,y+128,'ro'));
 r+=P(`M${x+50} ${y+128}V${y+142}`)+TERM(x+50,y+145,'S','middle',0,18);
 return r}

/* ---------- graphs ---------- */
function ax(x0,y0,x1,y1,xl,yl){return P(`M${x0} ${y1}V${y0}H${x1}`)+X(x0,y1-8,yl,'','middle')+X(x1+6,y0+4,xl)}
const pl=(pts,c)=>P('M'+pts.map(p=>p[0].toFixed(1)+' '+p[1].toFixed(1)).join('L'),c);
/* CMOS inverter VTC by solving iDN = iDP (matched, Vt = |Vtp|) */
function invV(vdd,vt,r=1){const idn=(vi,vo)=>{const ov=vi-vt;if(ov<=0)return 0;return r*(vo>=ov?ov*ov/2:ov*vo-vo*vo/2)},idp=(vi,vo)=>{const ov=vdd-vi-vt,sd=vdd-vo;if(ov<=0)return 0;return sd>=ov?ov*ov/2:ov*sd-sd*sd/2};
 const out=[];for(let i=0;i<=400;i++){const vi=vdd*i/400;let lo=0,hi=vdd;for(let j=0;j<60;j++){const m=(lo+hi)/2;if(idn(vi,m)-idp(vi,m)>0)hi=m;else lo=m}out.push([vi,(lo+hi)/2])}return out}
function invGraph(vdd,vt,o={}){const X0=92,Y0=250,W=300,H=200,sx=v=>X0+v/vdd*W,sy=v=>Y0-v/vdd*H;let r=ax(X0,Y0,X0+W+14,Y0-H-14,'vI (V)','vO (V)');
 const pts=invV(vdd,vt,o.r||1),vm=vdd/2,e=vdd*0.012,seg=(a,b,id)=>Gs(id,pl(pts.filter(q=>q[0]>=a-1e-9&&q[0]<=b+1e-9).map(([a,b])=>[sx(a),sy(b)]),'a'));r+=seg(0,vt,'c1')+seg(vt,vm-e,'c3')+seg(vm-e,vm+e,'c4')+seg(vm+e,vdd-vt,'c5')+seg(vdd-vt,vdd,'c2');
 const tk=(v,l)=>P(`M${sx(v)} ${Y0}v4`)+X(sx(v),Y0+16,l,'m','middle'),tky=(v,l)=>P(`M${X0-4} ${sy(v)}h4`)+X(X0-7,sy(v)+4,l,'m','end');
 r+=tk(vt,o.vtl||'Vt')+tk(vdd,o.vddl||'VDD')+tky(vdd,o.vohl||'VOH = VDD')+tky(0,'0');
 if(o.seg){const a=vm+vt,b=vm-vt;r+=Gs('seg',P(`M${X0} ${sy(a)}H${sx(vm)}M${X0} ${sy(b)}H${sx(vm)}M${sx(vm)} ${Y0}V${sy(vdd)}`,'dash')+tky(a,o.al||'VDD/2 + Vt')+tky(b,o.bl||'VDD/2 − Vt')+tk(vm,o.vml||'VM'))}
 if(o.nm){const il=(3*vdd+2*vt)/8,ih=(5*vdd-2*vt)/8;r+=Gs('nm',P(`M${sx(il)} ${Y0}V${sy(vdd)}M${sx(ih)} ${Y0}V${sy(vdd)}`,'dash')+X(sx(il),Y0+16,'VIL','ta','middle')+X(sx(ih),Y0+16,'VIH','ta','middle')+P(`M${X0+2} ${Y0-30}H${sx(il)-2}`,'a')+X((X0+sx(il))/2,Y0-34,'NML','ta','middle')+P(`M${sx(ih)+2} ${sy(vdd)+30}H${sx(vdd)-2}`,'a')+X((sx(ih)+sx(vdd))/2,sy(vdd)+24,'NMH','ta','middle'))}
 if(o.reg){const L=[[vt/2,'①'],[(vt+vm)/2,'③'],[vm,'④'],[(vm+vdd-vt)/2,'⑤'],[(vdd-vt+vdd)/2,'②']];L.forEach(([v,l],i)=>{const y=i==2?sy(vm)-4:sy(pts[Math.round(v/vdd*400)][1])-8;r+=X(sx(v)+(i==2?10:0),y,l,'ta','middle')})}
 return[r,X0+W+70,Y0+24]}
function nmosVTC(o={}){const X0=60,Y0=226,W=300,H=180,vdd=5,vt=1,K=2,sx=v=>X0+v/vdd*W,sy=v=>Y0-v/vdd*H;let r=ax(X0,Y0,X0+W+14,Y0-H-14,'vGS','vDS = vO');
 const pts=[];for(let i=0;i<=200;i++){const vi=vdd*i/200,ov=vi-vt;let vo;if(ov<=0)vo=vdd;else{let lo=0,hi=vdd;for(let j=0;j<50;j++){const m=(lo+hi)/2,id=m>=ov?K*ov*ov/2:K*(ov*m-m*m/2);(vdd-m)-id>0?lo=m:hi=m}vo=(lo+hi)/2}pts.push([vi,vo])}
 const ovB=(-1+Math.sqrt(1+2*K*vdd))/K,A=[vt,vdd],B=[vt+ovB,ovB],sg=(a,b,id)=>Gs(id,pl(pts.filter(q=>q[0]>=a-1e-9&&q[0]<=b+1e-9).map(([a,b])=>[sx(a),sy(b)]),'a'));r+=sg(0,vt,'cut')+sg(vt,B[0],'sat')+sg(B[0],vdd,'tri');
 r+=D(sx(A[0]),sy(A[1]))+X(sx(A[0])-2,sy(A[1])-7,'A','ta')+D(sx(B[0]),sy(B[1]))+X(sx(B[0])+6,sy(B[1])+3,'B','ta')+D(sx(vdd),sy(pts[200][1]))+X(sx(vdd),sy(pts[200][1])-8,'C','ta','middle');
 r+=P(`M${sx(B[0])} ${Y0}V${sy(B[1])}H${X0}`,'dash')+P(`M${sx(vt)} ${Y0}V${sy(vdd)}`,'dash')+X(sx(vt),Y0+16,'Vt','m','middle')+X(sx(vdd),Y0+16,'VDD','m','middle')+X(X0-6,sy(vdd)+4,'VDD','m','end');
 r+=X((X0+sx(vt))/2,sy(vdd)+16,'cutoff','m','middle')+(o.q?'':X(sx(B[0])+8,sy(vdd)+16,'saturation (amplifier)','ta'))+X((sx(B[0])+sx(vdd))/2,Y0-10,'triode','m','middle');
 if(o.q){const vq=vt+ovB*0.45,qi=pts.reduce((b,p)=>Math.abs(p[0]-vq)<Math.abs(b[0]-vq)?p:b),qx=sx(qi[0]),qy=sy(qi[1]);
  r+=Gs('q',D(qx,qy)+X(qx+7,qy-4,'Q','ta')+P(`M${qx} ${Y0}V${qy}H${X0}`,'dash'));
  const sinX=[],sinY=[];for(let i=0;i<=40;i++){const t=i/40*4*Math.PI;sinX.push([qx+5*Math.sin(t),Y0+6+i*1.2]);sinY.push([qx+70+i*2,qy+16*Math.sin(t)])}
  r+=Gs('vin',pl(sinX,'a')+X(qx+10,Y0+50,'vgs (small)','ta'))+Gs('vout',P(`M${qx+4} ${qy}H${qx+66}`,'dash')+pl(sinY,'a')+X(qx+110,qy-22,'vds: amplified, inverted','ta','middle'))}
 return[r,X0+W+70,Y0+(o.q?64:26)]}
function earlyG(){const X0=190,Y0=200,VA=8,sx=v=>X0+v*20,sy=v=>Y0-v*24;let r=P(`M${sx(-VA)-10} ${Y0}H${sx(10)+10}M${X0} ${Y0}V24`)+X(sx(10)+14,Y0+4,'vDS')+X(X0,16,'iD','','middle');
 [1,2,3].forEach(I=>{const k=0.5+I*0.35,line=v=>I*(1+v/VA),pts=[];for(let i=0;i<=30;i++){const v=k*i/30;pts.push([sx(v),sy(line(k)*(1-(1-v/k)**2))])}pts.push([sx(10),sy(line(10))]);r+=pl(pts,'a')+P(`M${sx(-VA)} ${Y0}L${sx(k)} ${sy(line(k))}`,'dash')});
 r+=D(sx(-VA),Y0)+X(sx(-VA)-4,Y0+18,'−VA = −1/λ')+X(X0,Y0+16,'0','m','middle')+X(sx(7),sy(3*(1+7/VA))+22,'slope = 1/ro','ta','middle')+X(sx(-VA),40,'ro = |VA| / ID','ta');
 return[r,sx(10)+50,Y0+28]}

/* ---------- inverter circuits ---------- */
function invC(x,o={}){const xt=x+40,yp=80,yn=160,xd=xt+30;let r=TERM(xd,26,o.vdd||'VDD','middle',0,-8)+P(`M${xd} 29V${yp-12}`)+Gs('qp',T('pmos',xt,yp,{g:null,ds:false,n:o.np||'QP'})+(o.cur?ARd(xd+8,yp+16,yp+34,'iDP'):''))+P(`M${xd} ${yp+12}V${yn-12}`)+Gs('qn',T('nmos',xt,yn,{g:null,ds:false,n:o.nn||'QN'})+(o.cur?ARd(xd+8,yn-34,yn-16,'iDN'):''))+P(`M${xd} ${yn+12}V200`)+GND(xd,200);
 r+=Gs('in',P(`M${xt} ${yp}H${x+14}V${yn}H${xt}M${x} 120H${x+14}`)+D(x+14,120)+`<circle cx="${x-3}" cy="120" r="3.2"/>`+X(x-9,124,o.in||'vI','ta','end')+(o.vin!=null?X(x-9,142,o.vin,'m','end'):''))+D(xd,120)+Gs('out',P(`M${xd} 120H${xd+(o.cl?92:42)}`)+OUT(xd+(o.cl?95:45),120,o.out||'vO'));
 if(o.cl)r+=Gs('cl',D(xd+66,120)+CV(xd+66,120,200,'CL')+GND(xd+66,200));
 return r}
function invEq(x,hi){let r=TERM(x,26,'VDD','middle',0,-8);
 if(hi)r+=SW(x,29,100,false)+P(`M${x} 100V120`)+rv(x,120,195,'rDSN')+GND(x,195)+X(x-14,70,'QP off','m','end');
 else r+=rv(x,29,100,'rDSP')+P(`M${x} 100V120`)+SW(x,120,190,false)+GND(x,190)+X(x-14,160,'QN off','m','end');
 r+=D(x,110)+P(`M${x} 110H${x+40}`)+OUT(x+43,110,hi?'vO = 0':'vO = VDD');return Gs('eq',r)}

/* ---------- figure table ---------- */
const N3=(a,b,c)=>row([G2(a),G2(b),G2(c)].map(x=>x),20);
const FIG={
 b_diode:(()=>{let r=TERM(160,26,'5 V','middle',0,-8)+P('M160 29V98')+D(160,60)+Gs('tie',P('M160 60H118V110H128')+X(176,80,'G tied to D','ta'))+Gs('q',T('nmos',128,110,{g:null}))+Gs('rs',rv(160,122,210,'RS = 10 kΩ'))+GND(160,210)+X(20,150,'Vt = 0.8 V')+X(20,168,"k'n(W/L) = 0.1 mA/V²")+'';return[r,300,236]})(),
 b_cs:(()=>{let r=TERM(160,26,'+5 V','middle',0,-8)+Gs('rd',rv(160,29,98,'RD = 2 kΩ',-10))+D(160,88)+Gs('vd',P('M160 88H200')+OUT(203,88,'VD'))+Gs('q',T('nmos',130,110))+Gs('gate',P('M130 110H96V140')+GND(96,140)+X(96,104,'0 V','m','middle'))+D(160,150)+Gs('vs',P('M160 122V150H200')+OUT(203,150,'VS'))+Gs('isrc',rv(160,150,226,'I = 2 mA'))+TERM(160,229,'−5 V','middle',0,18)+X(20,200,'Vt = 1 V')+X(20,218,"k'n(W/L) = 4 mA/V²");return[r,280,256]})(),
 b_mir:(()=>{let r=TERM(80,22,'V+','middle',0,-8)+Gs('r',rv(80,25,90,'R')+ARd(68,40,62,'')+X(42,56,'I1','ta','end'))+D(80,96)+P('M80 90V118')+Gs('q1',T('nmos',110,130,{s:-1,g:null,ds:false,n:'Q1'})+P('M80 96H118V130')+D(118,130))+P('M110 130H130')+Gs('q2',T('nmos',130,130,{g:null,ds:false,n:'Q2'}))+P('M80 142V190H160V142')+GND(120,190)+Gs('i2',P('M160 118V40')+ARd(168,48,74,'I2'))+X(160,32,'to the circuit','m','middle')+X(30,226,'I2 = I1 · (W/L)2 / (W/L)1','ta');return[r,290,236]})(),
 b_multi:(()=>{let r=TERM(50,22,'V+','middle',0,-8)+rv(50,25,90,'R')+X(36,60,'Ir','ta','end')+P('M50 90V118')+Gs('qr',T('nmos',80,130,{s:-1,g:null,ds:false,n:'Qr'})+P('M50 100H88V130')+D(88,130))+D(50,100)+P('M80 130H420');[[130,'Q1','I1'],[210,'Q2','I2'],[290,'Q3','I3'],[400,'Qn','In']].forEach(([x,n,i])=>{r+=Gs('outs',T('nmos',x,130,{g:null,ds:false,n})+P(`M${x+30} 118V40`)+ARd(x+38,50,76,i))+X(x+30,32,'circuit','m','middle')+P(`M${x+30} 142V190`)+D(x,130)});r+=X(345,124,'· · ·','m','middle')+P('M50 142V190H430')+GND(240,190)+X(20,226,'In = Ir · (W/L)n / (W/L)r','ta');return[r,460,236]})(),
 a_5mv:(()=>{let r=TERM(190,26,'5 V','middle',0,-8)+Gs('rd',rv(190,29,98,'RD = 1 kΩ',-10))+D(190,90)+Gs('out',P('M190 90H230')+OUT(233,90,'vO'))+Gs('q',T('nmos',160,110))+P('M160 110H90V128')+Gs('sig',VAC(90,139,'5 mV sin ωt'))+P('M90 150V158')+Gs('bat',BAT(90,172,'VGS = 1 V'))+P('M90 186V214M190 122V214H90')+GND(140,214)+X(20,26,'Vt = 0.8 V')+X(20,44,"k'n(W/L) = 1 mA/V²");return[r,290,240]})(),
 a_csd:csAmp({rs:false,n:{r1:'R1',r2:'R2',c1:'C1',c2:'C2'}}),
 a_byp:csAmp({n:{r1:'R1',r2:'R2',c1:'C1',c2:'C2',rs:'RS',cs:'C3'}}),
 cs:csAmp(),
 csrs:csAmp({bias:false,byp:false,cc:false,rl:false,n:{rs:'Rs'}}),
 cg:cgAmp(),a_cgb:cgAmp({bias:true}),
 cd:cdAmp(),a_cdb:cdAmp({bias:true}),
 pi:[Gs('pa',piM(20,30,false)+X(80,184,'(a) no ro','m','middle'))+Gs('pb',piM(200,30,true)+X(280,184,'(b) with ro','m','middle')),400,192],
 tm:[Gs('ta',tM(20,30,true)+X(70,210,'(a)','m','middle'))+Gs('tb',tM(190,30,true,'i')+X(240,210,'(b)','m','middle')),330,216],
 eq_pi:[Gs('pi',piM(34,30,true))+X(112,182,'Π-Model','','middle'),220,190],
 eq_t:[Gs('t',tM(56,22,true))+X(106,210,'T-Model','','middle'),220,216],
 csac:(()=>{let r=Gs('sig',VAC(40,110,'vsig')+P('M40 99V60')+rh(40,110,60,'Rsig'))+P('M110 60H215')+Gs('rin',rv(130,60,160,'RG1',-10)+rv(170,60,160,'RG2',-10)+D(130,60)+D(170,60)+X(150,192,'Rin = RG1 ‖ RG2','ta','middle'))+Gs('gs',`<circle cx="215" cy="60" r="2.4"/>`+X(215,44,'G','ta','middle')+PM(215,82,'+')+X(222,114,'vgs')+PM(215,142,'−')+`<circle cx="215" cy="160" r="2.4"/>`)+P('M40 121V160H430M280 60H430M280 60V86M280 134V160')+Gs('dep',DEP(280,110,'gm·vgs'))+Gs('ro',rv(350,60,160,'ro'))+Gs('rd',rv(390,60,160,'RD'))+Gs('rl',rv(430,60,160,'RL'))+Gs('out',P('M430 60H456')+OUT(459,60,'vo'))+[280,350,390].map(x=>D(x,60)+D(x,160)).join('')+X(280,44,'D','ta','middle')+X(280,186,'S at ac ground','m','middle')+GND(150,160)+Gs('rol',X(390,192,'Ro = ro ‖ RD','ta','middle'));return[r,500,204]})(),
 sf:(()=>{let r=Gs('sig',VAC(40,120,'vsig')+P('M40 109V60')+rh(40,110,60,'Rsig'))+P('M110 60H170')+D(130,60)+Gs('rin',rv(130,60,200,'R1‖R2',-10))+Gs('gs',`<circle cx="172" cy="60" r="2.4"/>`+X(172,46,'G','ta','middle')+PM(180,84,'+')+X(186,104,'vgs')+PM(180,124,'−'))+P('M172 62V70M172 120V140H250')+P('M250 30V83M250 107V140')+Gs('dep',DEP(250,95,'gm·vgs'))+X(256,22,'D at ac ground','m')+P('M250 30H330')+Gs('ro',rv(330,30,140,'ro'))+P('M250 140H380')+D(250,140)+D(330,140)+X(244,158,'S','ta','end')+D(380,140)+Gs('rs',rv(380,140,200,'Rs'))+Gs('out',P('M380 140H410')+OUT(413,140,'vo'))+P('M40 131V200H380')+GND(200,200);return[r,450,226]})(),
 cfg:(()=>{const a=csAmp({bias:false,rs:false,byp:false,cc:false,rl:false,n:{rsig:'Rsig'}}),b=cgAmp(),c=cdAmp();return[`<g transform="scale(.62)">${a[0]}</g><g transform="translate(${a[1]*.62},0) scale(.62)">${b[0]}</g><g transform="translate(${(a[1]+b[1])*.62},0) scale(.62)">${c[0]}</g>`+X(a[1]*.31,182,'(a) common source','ta','middle')+X(a[1]*.62+b[1]*.31,182,'(b) common gate','ta','middle')+X((a[1]+b[1])*.62+c[1]*.31,182,'(c) common drain','ta','middle'),(a[1]+b[1]+c[1])*.62,192]})(),
 nor:gate(s('A','B'),p('A','B')),
 nand:gate(p('A','B'),s('A','B')),
 cx:gate(p('A',s('B',p('C','D'))),s('A',p('B',s('C','D')))),
 c_5in:gate(p(s('A','B'),s('C','D','E')),s(p('A','B'),p('C','D','E')),{vdd:'5 V'}),
 q3:gate(s(p('A',s('B','C')),'D'),p(s('A',p('B','C')),'D')),
 xor:gate(p(s('A̅','B'),s('A','B̅')),p(s('A','B'),s('A̅','B̅'))),
 apb:row([half(p('A',s('B',p('C','D'))),'nmos','PDN'),half(s(p('B',s('C','D')),'A'),'pmos','PUN')],30),
 apbc:row([half(p('A',s('B','C')),'nmos','Y̅ = A + BC')]),
 c_abc:row([half(s('A',p('B','C')),'nmos','PDN: Y̅ = A(B + C)'),half(p('A',s('B','C')),'pmos','PUN: Y = A̅ + B̅C̅')],30),
 pun3:row([half(s('A',p('B','C','D')),'pmos','Y = A̅(B̅ + C̅ + D̅)')]),
 pdn:row([half(p('A','B'),'nmos','Y̅ = A + B'),half(s('A','B'),'nmos','Y̅ = AB'),half(p('A',s('B','C')),'nmos','Y̅ = A + BC')],24),
 pun:row([half(p('A','B'),'pmos','Y = A̅ + B̅'),half(s('A','B'),'pmos','Y = A̅B̅'),half(p('A',s('B','C')),'pmos','Y = A̅ + B̅C̅')],24),
 c_res:row([G2(gate('R',p('A','B'),{vdd:'5 V'}),'NOR'),G2(gate('R',s('A','B'),{vdd:'5 V'}),'NAND'),G2(gate('R',p('A',s('B','C')),{vdd:'5 V'}),'Y̅ = A + BC')],16),
 inv:[invC(40,{cur:true}),230,220],
 eq_inv:[invC(40,{in:'X',out:'Y'}),220,220],
 pwr:[invC(50,{in:'Vin',out:'Vout',cl:true}),300,220],
 invlo:[invC(80,{vin:'vI = 0'})+invEq(330,false),440,220],
 invhi:[invC(80,{vin:'vI = VDD'})+invEq(330,true),440,220],
 sfq:(()=>{let r=Gs('sig',VAC(60,130,'vsig')+P('M60 119V60H127'))+P('M60 141V220H240')+Gs('gs',`<circle cx="130" cy="60" r="2.6"/>`+X(130,46,'G','ta','middle')+PM(138,82,'+')+X(144,100,'vgs')+PM(138,118,'−')+`<circle cx="130" cy="130" r="2.6"/>`)+P('M133 130H200')+P('M200 40H270')+X(206,30,'D (ac ground)','m')+Gs('dep',P('M200 40V73M200 97V130')+DEP(200,85,'gm·vgs'))+Gs('ro',rv(270,40,130,'ro'))+P('M200 130H320')+D(200,130)+D(240,130)+D(270,130)+X(196,148,'S','ta','end')+Gs('rs',rv(240,130,220,'Rs'))+Gs('out',P('M270 130H320')+OUT(323,130,'vo'))+GND(150,220);return[r,370,246]})(),
 e5ac:(()=>{let r=Gs('sig',VAC(40,120,'vsig')+P('M40 109V60')+rh(40,110,60,'Rsig'))+P('M110 60H177')+Gs('rin',rv(140,60,200,'RG1‖RG2',-10))+D(140,60)+Gs('gs',`<circle cx="180" cy="60" r="2.6"/>`+X(180,46,'G','ta','middle')+PM(188,84,'+')+X(194,100,'vgs')+PM(188,118,'−')+`<circle cx="180" cy="134" r="2.6"/>`)+P('M183 134H270')+X(176,152,'S','ta','end')+P('M270 40H460')+Gs('dep',P('M270 40V72M270 96V134')+DEP(270,84,'gm·vgs'))+Gs('ro',P('M270 40H330M270 134H330')+rv(330,40,134,'ro'))+D(270,134)+Gs('rs',rv(270,134,200,'RS',-10))+Gs('rd',rv(400,40,200,'RD'))+Gs('rl',rv(450,40,200,'RL'))+Gs('out',P('M450 40H480')+OUT(483,40,'vo'))+D(270,40)+D(330,40)+D(400,40)+P('M40 131V200H450')+GND(200,200)+X(270,28,'D','ta','middle');return[r,520,226]})(),
 e3:gate(p(s('A','B'),s('C',p('A','B'))),p(s('A','B'),s('C',p('A','B')))),
 e4:gate(s(p('A','B'),p('C','D')),p(s('A','B'),s('C','D'))),
 e5:csAmp({byp:false,n:{rsig:'Rsig 2k',r1:'RG1 300k',r2:'RG2 200k',rd:'RD 3k',rs:'RS 2k',rl:'RL 3k',vdd:'12 V'}}),
 e6vtc:invGraph(10,1,{seg:true,nm:true,vtl:'1',vddl:'10',vohl:'10',al:'6',bl:'4',vml:'5'}),
 vtc:nmosVTC(),ssq:nmosVTC({q:true}),early:earlyG(),
 invvtc:invGraph(5,1,{seg:true,reg:true}),
 nm:invGraph(5,1,{nm:true,vml:'VM = VDD/2'}),
 p5vtc:invGraph(3.3,1,{seg:true,vtl:'1',vddl:'3.3',vohl:'3.3',al:'2.65',bl:'0.65',vml:'Xt = 1.65'})
};
const DEFS='<svg class="dg" width="0" height="0" style="position:absolute"><defs><marker id="ar" markerWidth="7" markerHeight="7" refX="6" refY="3.5" orient="auto" markerUnits="userSpaceOnUse"><path d="M0 0L7 3.5L0 7z" class="f"/></marker></defs></svg>';
const SVG=k=>{const f=FIG[k];return f?`<svg class="dg" viewBox="0 0 ${f[1]} ${f[2]}" style="max-width:${Math.round(f[1]*1.5)}px" role="img">${f[0]}</svg>`:''};
