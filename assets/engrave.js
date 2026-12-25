"use strict";
/* 雕版：钞票上的线条都从这里来。每一类用一种颜色加一种刻线，分不清颜色的人也能靠线条认。 */
const Engrave=(()=>{
  const mk=(w,h)=>{const c=document.createElement('canvas');c.width=w;c.height=h;return c};
  // 十种刻线。画在 48×48 的格子里，四边接得上。
  const M={
    wave(c){for(let y=-6;y<54;y+=6){c.beginPath();for(let x=-2;x<=50;x+=2)c.lineTo(x,y+1.7*Math.sin(x/48*4*Math.PI));c.stroke()}},
    diag(c){for(let k=-48;k<=48;k+=6){c.beginPath();c.moveTo(k-2,50);c.lineTo(k+50,-2);c.stroke()}},
    anti(c){for(let k=0;k<=96;k+=6){c.beginPath();c.moveTo(k+2,50);c.lineTo(k-50,-2);c.stroke()}},
    cross(c){for(let k=-48;k<=96;k+=8){c.beginPath();c.moveTo(k-2,50);c.lineTo(k+50,-2);c.moveTo(k+2,50);c.lineTo(k-50,-2);c.stroke()}},
    vert(c){for(let x=0;x<=48;x+=6){c.beginPath();for(let y=-2;y<=50;y+=2)c.lineTo(x+1.7*Math.sin(y/48*4*Math.PI),y);c.stroke()}},
    dots(c){for(let y=0;y<=48;y+=8)for(let x=0;x<=48;x+=8){for(const o of[0,4]){c.beginPath();c.arc(x+o,y+o,1.05,0,7);c.fill()}}},
    scale(c){for(let y=-8;y<=56;y+=8)for(let x=-16;x<=64;x+=16){c.beginPath();c.arc(x+((y/8)&1?8:0),y,8,0,Math.PI);c.stroke()}},
    ring(c){for(const[x,y]of[[0,0],[48,0],[0,48],[48,48],[24,24]])for(const r of[4,9,14]){c.beginPath();c.arc(x,y,r,0,7);c.stroke()}},
    zig(c){for(let y=-6;y<=54;y+=6){c.beginPath();for(let x=-6;x<=54;x+=6)c.lineTo(x,y+((x/6)&1?2.4:-2.4));c.stroke()}},
    horiz(c){for(let y=0;y<=48;y+=4){c.beginPath();c.moveTo(-1,y);c.lineTo(49,y);c.stroke()}},
    none(){}};
  const T={};
  function tile(m,tint,ink,a=.5){const k=m+tint+ink+a;if(T[k])return T[k];const s=2,cv=mk(48*s,48*s),c=cv.getContext('2d');c.scale(s,s);c.fillStyle=tint;c.fillRect(0,0,48,48);c.strokeStyle=c.fillStyle=ink;c.globalAlpha=a;c.lineWidth=.72;M[m](c);return T[k]=cv}
  const P=new WeakMap();
  // z：当前放大倍数。刻线在屏幕上的疏密不变，跟着地图一起移动。
  function pat(ctx,m,tint,ink,z,a){const t=tile(m,tint,ink,a);let g=P.get(ctx);if(!g)P.set(ctx,g=new Map());let p=g.get(t);if(!p)g.set(t,p=ctx.createPattern(t,'repeat'));p.setTransform(new DOMMatrix().scale(.5/z*.82));return p}
  // 扭索纹：几条正弦线绕着一个圆，层层错开
  function rosette(c,x,y,R,n,k,ink,a,lw=.6,ph=0){c.save();c.translate(x,y);c.strokeStyle=ink;c.globalAlpha=a;c.lineWidth=lw;for(let j=0;j<n;j++){c.beginPath();for(let i=0;i<=360;i++){const t=i/360*2*Math.PI,r=R*(.62+.3*Math.sin(k*t+j/n*2*Math.PI+ph)+.08*Math.sin(3*k*t));c.lineTo(r*Math.cos(t),r*Math.sin(t))}c.stroke()}c.restore()}
  // 底纹：彩虹印刷的渐变，加一层很淡的扭索
  function ground(w,h,dpr,small){const cv=mk(Math.round(w*dpr),Math.round(h*dpr)),c=cv.getContext('2d');c.scale(dpr,dpr);let g=c.createLinearGradient(0,0,w,h*.35);g.addColorStop(0,'#f5e4e4');g.addColorStop(.34,'#f1ece1');g.addColorStop(.68,'#dfebe5');g.addColorStop(1,'#dde6ee');c.fillStyle=g;c.fillRect(0,0,w,h);
    c.lineWidth=.6;for(let j=0;j<34;j++){c.beginPath();c.strokeStyle=j&1?'rgba(122,20,40,.085)':'rgba(29,111,92,.10)';for(let x=-10;x<=w+10;x+=6){const u=x/w;c.lineTo(x,h*(j+.5)/34+13*Math.sin(u*9+j*.42)+7*Math.sin(u*23-j*.3))}c.stroke()}
    const R=Math.min(w,h)*(small?.34:.4);rosette(c,w*.985,h*.99,R,26,9,'#7a1428',.13);rosette(c,w*.015,h*.99,R*.8,22,8,'#1d6f5c',.13);rosette(c,w*.99,h*.02,R*.72,20,7,'#265a9c',.11);return cv}
  // 刻出来的大字：里面是横线，外面一道细边，右下一层影线
  function numeral(cv,text,unit,size,pre){const d=Math.min(devicePixelRatio||1,2),c=cv.getContext('2d');const F='700 '+size+'px '+NUM,f2='400 '+size*.4+'px '+WEI;c.font=F;const w1=c.measureText(text).width;c.font=f2;const wu=c.measureText(unit).width,wp=pre?c.measureText(pre).width+6:0,W=Math.ceil(w1+wu+wp+16),H=Math.ceil(size*1.02);
    if(cv.width!==W*d||cv.height!==H*d){cv.width=W*d;cv.height=H*d}cv.style.width=W+'px';cv.style.height=H+'px';cv.style.setProperty('width',W+'px','important');cv.style.setProperty('height',H+'px','important');c.setTransform(d,0,0,d,0,0);c.clearRect(0,0,W,H);c.textBaseline='alphabetic';const y=size*.82;
    c.fillStyle='#26181c';c.font=f2;if(pre)c.fillText(pre,2,y);c.fillText(unit,wp+w1+8,y);c.font=F;
    const t=mk(8,6),q=t.getContext('2d');q.strokeStyle='#7a1428';q.lineWidth=1;q.beginPath();for(let i=0;i<3;i++){q.moveTo(0,i*2+.5);q.lineTo(8,i*2+.5)}q.globalAlpha=.55;q.stroke();
    c.fillStyle=c.createPattern(t,'repeat');c.fillText(text,wp+5,y+3);c.fillStyle='#f7efee';c.fillText(text,wp+2,y);
    const g=mk(4,Math.ceil(size*1.1)),r=g.getContext('2d');for(let i=0;i<g.height;i+=2.4){const v=i/g.height;r.fillStyle='#7a1428';r.fillRect(0,i,4,.7+1.5*Math.max(0,Math.min(1,Math.abs(v-.42)*2.6)))}
    c.save();const p=c.createPattern(g,'repeat');c.fillStyle=p;c.fillText(text,wp+2,y);c.restore();c.strokeStyle='#5c0e1d';c.lineWidth=1.1;c.strokeText(text,wp+2,y)}
  return{tile,pat,rosette,ground,numeral,M:Object.keys(M)}})();
