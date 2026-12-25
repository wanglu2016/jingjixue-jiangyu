"use strict";
const $=(s,e=document)=>e.querySelector(s),$$=(s,e=document)=>[...e.querySelectorAll(s)];
const esc=s=>String(s).replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
const clamp=(x,a,b)=>x<a?a:x>b?b:x,lerp=(a,b,t)=>a+(b-a)*t;
const yr=y=>y<0?'前'+(-y):''+y,yrn=y=>yr(y)+'年';
const pct=x=>x>=9.95?Math.round(x)+'%':x>=.95?x.toFixed(1)+'%':x.toFixed(2)+'%';
const zi=n=>n>=1e8?(n/1e8).toFixed(2)+'亿':n>=1e6?Math.round(n/1e4)+'万':n>=1e4?(n/1e4).toFixed(1)+'万':n.toLocaleString('en-US');
const WEI='"Wei","Noto Sans SC","Songti SC","STSong","SimSun",serif',NUM='"Num","Wei","Didot","Bodoni MT",serif',SANS='"Noto Sans SC","PingFang SC","Microsoft YaHei",sans-serif';
const calm=matchMedia('(prefers-reduced-motion:reduce)').matches;
function pw(P){return{f(y){if(y<=P[0][0])return P[0][1];for(let i=1;i<P.length;i++)if(y<=P[i][0]){const[a,u]=P[i-1],[b,v]=P[i];return u+(v-u)*(y-a)/(b-a)}return P[P.length-1][1]},g(x){if(x<=P[0][1])return P[0][0];for(let i=1;i<P.length;i++)if(x<=P[i][1]){const[a,u]=P[i-1],[b,v]=P[i];return a+(b-a)*(x-u)/(v-u)}return P[P.length-1][0]}}}
const h01=n=>((Math.imul(n+11,2654435761)>>>0)%1000)/1000;
// 提示框
const tipEl=document.createElement('div');tipEl.id='tip';tipEl.hidden=true;document.body.append(tipEl);
function tip(h,x,y){if(!h){tipEl.hidden=true;return}tipEl.innerHTML=h;tipEl.hidden=false;const w=tipEl.offsetWidth,hh=tipEl.offsetHeight;tipEl.style.left=clamp(x+16,6,innerWidth-w-6)+'px';tipEl.style.top=(y+18+hh>innerHeight?y-hh-12:y+18)+'px'}
// 画布：缩放、平移、点选。o:{draw,hover,leave,click,xonly,max}
function Stage(cv,o){const S={k:1,x:0,y:0,w:0,h:0,dpr:1,ctx:cv.getContext('2d')};let raf=0;
  S.draw=()=>{if(!raf)raf=requestAnimationFrame(()=>{raf=0;if(S.w)o.draw(S)})};
  S.now=()=>{if(raf){cancelAnimationFrame(raf);raf=0}if(S.w)o.draw(S)};
  const size=()=>{const r=cv.getBoundingClientRect();S.dpr=Math.min(devicePixelRatio||1,2);if(!r.width||!r.height)return;S.w=r.width;S.h=r.height;cv.width=Math.round(S.w*S.dpr);cv.height=Math.round(S.h*S.dpr);o.size&&o.size(S);S.now()};
  new ResizeObserver(size).observe(cv);
  const lim=()=>{S.k=clamp(S.k,1,o.max||12);S.x=clamp(S.x,S.w*(1-S.k),0);S.y=o.xonly?0:clamp(S.y,S.h*(1-S.k),0)};
  S.zoom=(f,px=S.w/2,py=S.h/2)=>{const k=clamp(S.k*f,1,o.max||12);f=k/S.k;S.k=k;S.x=px-(px-S.x)*f;S.y=py-(py-S.y)*f;lim();zm();o.moved&&o.moved(S);S.draw()};
  const zm=()=>cv.parentNode.classList.toggle('zoomed',S.k>1.02);
  S.home=()=>{S.k=1;S.x=S.y=0;zm();o.moved&&o.moved(S);S.draw()};
  S.fly=(k,x,y)=>{S.k=k;S.x=S.w/2-x*k;S.y=S.h/2-y*k;lim();zm();o.moved&&o.moved(S);S.draw()};
  if(o.still)cv.style.touchAction='auto';const P=new Map();let mv=0,last=null;const at=e=>{const r=cv.getBoundingClientRect();return[e.clientX-r.left,e.clientY-r.top]};
  if(!o.still)cv.addEventListener('wheel',e=>{e.preventDefault();const p=at(e);S.zoom(Math.exp(-e.deltaY*(e.ctrlKey?.01:.0016)),...p)},{passive:false});
  cv.addEventListener('pointerdown',e=>{cv.setPointerCapture(e.pointerId);P.set(e.pointerId,at(e));mv=0;last=null});
  cv.addEventListener('pointermove',e=>{const p=at(e);if(P.has(e.pointerId)){const q=P.get(e.pointerId);P.set(e.pointerId,p);if(P.size===1){const dx=p[0]-q[0],dy=p[1]-q[1];mv+=Math.abs(dx)+Math.abs(dy);if(mv>4&&!o.still){if(S.k===1&&e.pointerType==='touch'&&Math.abs(dy)>Math.abs(dx))scrollBy(0,-dy);S.x+=dx;S.y+=dy;lim();o.moved&&o.moved(S);S.draw();tip()}}else if(P.size===2){const[a,b]=[...P.values()],d=Math.hypot(a[0]-b[0],a[1]-b[1]);mv=99;if(last)S.zoom(d/last,(a[0]+b[0])/2,(a[1]+b[1])/2);last=d}}else if(e.pointerType!=='touch')o.hover&&o.hover(p[0],p[1],e.clientX,e.clientY)});
  const up=e=>{if(!P.has(e.pointerId))return;P.delete(e.pointerId);last=null;if(mv<=4&&e.type==='pointerup'){const p=at(e);o.click&&o.click(p[0],p[1])}};
  cv.addEventListener('pointerup',up);cv.addEventListener('pointercancel',up);cv.addEventListener('pointerleave',()=>{tip();o.leave&&o.leave()});
  return S}
// 时间轴。o:{draw(ctx,w,h),set(u)}，u 在 0–1
function Track(el,o){const cv=document.createElement('canvas');el.append(cv);const T={w:0,h:0};el.tabIndex=0;el.setAttribute('role','slider');
  T.draw=()=>{const r=el.getBoundingClientRect(),d=Math.min(devicePixelRatio||1,2);if(!r.width)return;T.w=r.width;T.h=r.height;cv.width=T.w*d;cv.height=T.h*d;const c=cv.getContext('2d');c.setTransform(d,0,0,d,0,0);o.draw(c,T.w,T.h)};
  let on=0;const go=e=>{const r=el.getBoundingClientRect();o.set(clamp((e.clientX-r.left)/r.width,0,1))};
  el.addEventListener('pointerdown',e=>{on=1;el.setPointerCapture(e.pointerId);go(e)});el.addEventListener('pointermove',e=>on&&go(e));['pointerup','pointercancel'].forEach(t=>el.addEventListener(t,()=>on=0));
  el.addEventListener('keydown',e=>{const d={ArrowRight:1,ArrowLeft:-1}[e.key];if(d){e.preventDefault();o.step(d)}});new ResizeObserver(T.draw).observe(el);return T}
function Player(btn,tick,done){let on=false,t=0;const I=['<svg viewBox="0 0 20 20"><path d="M5 2l13 8-13 8z"/></svg>','<svg viewBox="0 0 20 20"><path d="M4 2h4v16H4zM12 2h4v16h-4z"/></svg>'];
  const P={get on(){return on},set(v){if(v===on)return;on=v;btn.innerHTML=I[+on];btn.setAttribute('aria-label',on?'暂停':'播放');if(on){t=performance.now();requestAnimationFrame(f)}else done&&done()}};
  const f=n=>{if(!on)return;const d=Math.min(.1,(n-t)/1000);t=n;if(tick(d)===false)P.set(false);else requestAnimationFrame(f)};
  btn.innerHTML=I[0];btn.setAttribute('aria-label','播放');btn.onclick=()=>P.set(!on);addEventListener('keydown',e=>{if(e.key===' '&&!/INPUT|BUTTON|A/.test(e.target.tagName)){e.preventDefault();P.set(!on)}});return P}
function Tabs(show){const B=$$('.tabs button');const go=k=>{B.forEach(b=>b.setAttribute('aria-selected',b.dataset.t===k));$('.body').scrollTop=0;show(k)};B.forEach(b=>b.onclick=()=>go(b.dataset.t));return go}
function Finder(look){const inp=$('.find input'),box=$('.sug');let R=[],i=0;const paint=()=>{box.hidden=!R.length;box.innerHTML=R.map((r,j)=>`<button class="${j===i?'on':''}" data-j="${j}">${esc(r.t)}<span>${esc(r.s||'')}</span></button>`).join('')};
  const pick=r=>{box.hidden=true;inp.blur();r.go()};inp.oninput=()=>{const q=inp.value.trim();R=q?look(q).slice(0,30):[];i=0;paint()};
  inp.onkeydown=e=>{if(e.key==='ArrowDown'||e.key==='ArrowUp'){e.preventDefault();i=clamp(i+(e.key==='ArrowDown'?1:-1),0,R.length-1);paint()}else if(e.key==='Enter'&&R[i])pick(R[i]);else if(e.key==='Escape')box.hidden=true};
  box.addEventListener('pointerdown',e=>{const b=e.target.closest('button');if(b){e.preventDefault();pick(R[+b.dataset.j])}});inp.onblur=()=>setTimeout(()=>box.hidden=true,150);inp.onfocus=()=>inp.oninput()}
function getHash(){return Object.fromEntries(new URLSearchParams(location.hash.slice(1)))}
let hT=0;function setHash(o){clearTimeout(hT);hT=setTimeout(()=>{const s=Object.entries(o).filter(([,v])=>v!=null&&v!=='').map(([k,v])=>k+'='+encodeURIComponent(v)).join('&');history.replaceState(null,'','#'+s)},250)}
const seg=(el,cb)=>$$('button',el).forEach(b=>b.onclick=()=>{$$('button',el).forEach(x=>x.setAttribute('aria-pressed',x===b));cb(b.dataset.v)});
const setSeg=(el,v)=>$$('button',el).forEach(x=>x.setAttribute('aria-pressed',x.dataset.v===v));
// 把一个名字分成 L 行：英文和数字不拆开，各行尽量一样长；fitName 找一个半径 r 的圆里能放的最大字号
const zw=c=>c.charCodeAt(0)<0x2e80?.56:1,toks=n=>n.match(/[A-Za-z0-9&]+|[^A-Za-z0-9&]/g)||[],tw=t=>[...t].reduce((a,c)=>a+zw(c),0);
function splitN(n,L){const T=toks(n),tot=tw(n);if(L<2)return[n];const o=[];let cur='',w=0,left=tot,k=L;for(const t of T){const x=tw(t),goal=left/k;if(cur&&k>1&&(w+x>goal+.51||(w>=goal-.01))&&!/^[，–·）]$/.test(t)){o.push(cur);left-=w;k--;cur='';w=0}cur+=t;w+=x}if(cur)o.push(cur);return o}
const fitCache=new Map();function fitName(n,r){let q=fitCache.get(n);if(!q){q=[1,2,3].map(L=>{const l=splitN(n,L);return[l,Math.max(...l.map(tw)),l.length]});fitCache.set(n,q)}let b=[0,q[0][0]];for(const[l,w,L]of q){const f=Math.min(1.86*r*(L>1?.96:1)/w,1.62*r/(L*1.18));if(f>b[0]*1.04)b=[f,l]}return b}
const link=id=>/^w/.test(id)?'https://www.nber.org/papers/'+id:'https://cepr.org/publications/'+id.toLowerCase().replace(/ .*/,'');
