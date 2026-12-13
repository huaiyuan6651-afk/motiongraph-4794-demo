# -*- coding: utf-8 -*-
"""按 R3 买方审重做 201/204/207：层层推进 + 高密度 + 三组视觉语言互异，
   且都脱离现有「深底发光点」与「浅米白扁平几何」两个同族版式。"""
import os
ROOT = os.path.dirname(os.path.abspath(__file__))

UTILS = r'''
const c=document.getElementById('c'),x=c.getContext('2d');
const W=1920,H=1080,TAU=Math.PI*2;
const clamp01=t=>t<0?0:(t>1?1:t);
const seg=(u,a,b)=>clamp01((u-a)/(b-a));
const easeOut=t=>1-Math.pow(1-t,3);
const easeIn=t=>t*t*t;
const easeInOut=t=>t<.5?4*t*t*t:1-Math.pow(-2*t+2,3)/2;
const lerp=(a,b,t)=>a+(b-a)*t;
function rnd(i,s){const v=Math.sin((i+1)*127.1+(s||0)*311.7)*43758.5453;return v-Math.floor(v);}
function fill(bg){x.fillStyle=bg;x.fillRect(0,0,W,H);}
function disc(px,py,r,col,a){x.save();x.globalAlpha=a===undefined?1:a;x.fillStyle=col;x.beginPath();x.arc(px,py,Math.max(0,r),0,TAU);x.fill();x.restore();}
function ring(px,py,r,col,w,a,arc){x.save();x.globalAlpha=a===undefined?1:a;x.strokeStyle=col;x.lineWidth=w||2;x.beginPath();x.arc(px,py,Math.max(0,r),0,arc||TAU);x.stroke();x.restore();}
function rect(px,py,w,h,col,a){x.save();x.globalAlpha=a===undefined?1:a;x.fillStyle=col;x.fillRect(px,py,w,h);x.restore();}
function line(x1,y1,x2,y2,col,w,a){x.save();x.globalAlpha=a===undefined?1:a;x.strokeStyle=col;x.lineWidth=w||2;x.beginPath();x.moveTo(x1,y1);x.lineTo(x2,y2);x.stroke();x.restore();}
function txt(s,px,py,size,col,a,align,weight){x.save();x.globalAlpha=a===undefined?1:a;x.fillStyle=col;x.font=(weight||700)+' '+size+'px "Arial Black","Microsoft YaHei",sans-serif';x.textAlign=align||'left';x.textBaseline='middle';x.fillText(s,px,py);x.restore();}
function glow(px,py,r,col,a){const g=x.createRadialGradient(px,py,0,px,py,r);g.addColorStop(0,col);g.addColorStop(1,'rgba(0,0,0,0)');x.save();x.globalAlpha=a===undefined?1:a;x.fillStyle=g;x.beginPath();x.arc(px,py,r,0,TAU);x.fill();x.restore();}
function bez(p0,p1,p2,p3,t){const mt=1-t;return [mt*mt*mt*p0[0]+3*mt*mt*t*p1[0]+3*mt*t*t*p2[0]+t*t*t*p3[0],mt*mt*mt*p0[1]+3*mt*mt*t*p1[1]+3*mt*t*t*p2[1]+t*t*t*p3[1]];}
function poly(pts,col,a){x.save();x.globalAlpha=a===undefined?1:a;x.fillStyle=col;x.beginPath();x.moveTo(pts[0][0],pts[0][1]);for(let i=1;i<pts.length;i++)x.lineTo(pts[i][0],pts[i][1]);x.closePath();x.fill();x.restore();}
function ribbon(p0,p1,p2,p3,w,col,a){
  const N=44,top=[],bot=[];
  for(let k=0;k<=N;k++){
    const tt=k/N,p=bez(p0,p1,p2,p3,tt);
    const ea=bez(p0,p1,p2,p3,Math.max(0,tt-0.002)),eb=bez(p0,p1,p2,p3,Math.min(1,tt+0.002));
    const dx=eb[0]-ea[0],dy=eb[1]-ea[1],L=Math.hypot(dx,dy)||1;
    const nx=-dy/L*w/2,ny=dx/L*w/2;
    top.push([p[0]+nx,p[1]+ny]);bot.push([p[0]-nx,p[1]-ny]);
  }
  x.save();x.globalAlpha=a===undefined?1:a;x.fillStyle=col;x.beginPath();x.moveTo(top[0][0],top[0][1]);
  for(let k=1;k<top.length;k++)x.lineTo(top[k][0],top[k][1]);
  for(let k=bot.length-1;k>=0;k--)x.lineTo(bot[k][0],bot[k][1]);
  x.closePath();x.fill();x.restore();
}
'''

HEAD = '''<!DOCTYPE html><html lang="zh-CN"><head><meta charset="utf-8"><title>{title}</title>
<style>html,body{{margin:0;padding:0;background:{bg};overflow:hidden}}canvas{{display:block;width:1920px;height:1080px}}</style>
</head><body><canvas id="c" width="1920" height="1080"></canvas><script>
/* {sid} — {desc} 确定性逐帧, window.seekTo(t) */
'''

def build(sid, title, bg, desc, body):
    html = HEAD.format(title=title, bg=bg, sid=sid, desc=desc) + UTILS + '\n' + body + '\nwindow.seekTo=draw;draw(0);\n</script></body></html>\n'
    d = os.path.join(ROOT, sid, 'project')
    os.makedirs(d, exist_ok=True)
    open(os.path.join(d, 'index.html'), 'w', encoding='utf-8').write(html)
    print('BUILT', sid, len(html), 'chars')

# ============ 201 构成主义动态拼贴 · 12s ============
body201 = r'''
const D=12;
const K={paper:'#F2EDE4',ink:'#151515',red:'#E5342A',blue:'#1D3557',yellow:'#F2A63B',gray:'#B4AC9D'};
function draw(t){
  const u=clamp01(t/D);
  fill(K.paper);
  x.save();x.globalAlpha=0.5*seg(u,0,0.1)*(1-0.55*seg(u,0.82,1));
  const sc=0.45+0.55*easeOut(seg(u,0,0.3));
  x.translate(W/2,H/2);x.scale(sc,sc);x.translate(-W/2,-H/2);
  x.strokeStyle=K.gray;x.lineWidth=1;
  for(let g=96;g<W;g+=96){x.beginPath();x.moveTo(g,0);x.lineTo(g,H);x.stroke();}
  for(let g=96;g<H;g+=96){x.beginPath();x.moveTo(0,g);x.lineTo(W,g);x.stroke();}
  x.restore();
  const mv=easeInOut(seg(u,0.64,0.86));
  const rin=easeOut(seg(u,0.03,0.26));
  let rcx=lerp(-260,540,rin),rcy=lerp(430,470,rin),rr=lerp(0,220,rin);
  rcx=lerp(rcx,1330,mv);rcy=lerp(rcy,430,mv);rr=lerp(rr,150,mv);
  const toRing=seg(u,0.4,0.6);
  if(toRing<1)disc(rcx,rcy,rr,K.red,1);
  ring(rcx,rcy,rr*lerp(0.5,1,toRing),K.red,lerp(14,30,toRing),1);
  if(u>0.34){
    x.save();x.translate(rcx,rcy);x.rotate(u*2.2);x.strokeStyle=K.ink;x.lineWidth=7;x.globalAlpha=0.6*seg(u,0.34,0.5);
    for(let k=0;k<3;k++){x.beginPath();x.arc(0,0,rr*(0.28+k*0.22),k*1.2,k*1.2+1.5);x.stroke();}
    x.restore();
  }
  const bin=easeOut(seg(u,0.08,0.32));
  for(let i=0;i<3;i++){
    let bx=lerp(2100,1020+i*70,bin),by=lerp(-200,300+i*130,bin),ang=lerp(0.9,-0.42+i*0.06,bin);
    bx=lerp(bx,1500+i*40,mv);by=lerp(by,340+i*110,mv);
    x.save();x.globalAlpha=0.95;x.translate(bx,by);x.rotate(ang);x.fillStyle=K.blue;x.fillRect(-260,-26,520,52);x.restore();
  }
  const yin=easeOut(seg(u,0.16,0.42));
  for(let i=0;i<3;i++){
    const tx=1480+i*130;
    let ty=lerp(-260,720+(i%2)*80,yin);ty=lerp(ty,560+i*130,mv);
    const rot=yin*(0.5+i*0.7)+u*0.4;
    x.save();x.globalAlpha=0.95;x.translate(tx,ty);x.rotate(rot);x.fillStyle=K.yellow;
    x.beginPath();x.moveTo(0,-72);x.lineTo(64,54);x.lineTo(-64,54);x.closePath();x.fill();x.restore();
  }
  const cut=seg(u,0.34,0.44)*(1-seg(u,0.44,0.52));
  if(cut>0){x.save();x.globalAlpha=cut;x.fillStyle=K.ink;x.fillRect(lerp(0,W,seg(u,0.34,0.44))-8,0,16,H);x.restore();}
  for(let i=0;i<20;i++){
    const a=seg(u,0.4+rnd(i,1)*0.2,0.62+rnd(i,2)*0.25);
    if(a<=0)continue;
    const px=lerp(60,rnd(i,3)*W,a)*0.55+820,py=rnd(i,5)*H,sz=lerp(0,14+rnd(i,6)*18,a);
    x.save();x.globalAlpha=0.75;x.fillStyle=[K.red,K.blue,K.yellow,K.ink][i%4];x.fillRect(px,py,sz,sz*0.42);x.restore();
  }
  const hu=easeOut(seg(u,0.68,0.86));
  if(hu>0){
    const baseY=lerp(980,300,hu),word='KONSTRUKT';
    x.save();x.globalAlpha=seg(u,0.68,0.76);x.fillStyle=K.ink;
    x.font='900 150px "Arial Black","Microsoft YaHei",sans-serif';x.textBaseline='middle';
    let cxp=180;
    for(let k=0;k<word.length;k++){
      const ch=word[k],wch=x.measureText(ch).width;
      x.save();x.beginPath();x.rect(cxp,baseY-100,wch*seg(u,0.70+k*0.018,0.78+k*0.018),200);x.clip();
      x.fillText(ch,cxp,baseY);x.restore();cxp+=wch+4;
    }
    x.restore();
  }
  const subA=seg(u,0.84,0.96);
  txt('FORM · MOTION · ORDER',190,lerp(980,475,hu),36,K.blue,subA,'left',700);
  x.save();x.globalAlpha=subA;x.translate(1842,H/2);x.rotate(Math.PI/2);
  txt('No. 201 / 400 · CODE TO VIDEO',0,0,28,K.ink,subA,'center',600);x.restore();
  const fin=easeOut(seg(u,0.88,0.98));
  x.save();x.globalAlpha=fin;x.fillStyle=K.red;x.fillRect(1862,90,30,900*fin);x.restore();
}
'''
build('sample_000201','KONSTRUKT — 构成主义动态拼贴','#F2EDE4','构成主义动态拼贴：几何元素飞入-重组-聚合为海报，逐字大字标题',body201)

# ============ 204 丝带编织 · 12s ============
body204 = r'''
const D=12;
const RB={bg:'#EAE5DB',dark:'#26282B',red:'#D9483B',teal:'#1F8A80',blue:'#2C4A6E',gold:'#D9A441'};
function draw(t){
  const u=clamp01(t/D);
  fill(RB.bg);
  x.save();x.globalAlpha=0.10;x.strokeStyle=RB.dark;x.lineWidth=1;
  for(let g=-H;g<W;g+=34){x.beginPath();x.moveTo(g,0);x.lineTo(g+H,H);x.stroke();}
  x.restore();
  const weave=easeInOut(seg(u,0.28,0.66)),knot=easeInOut(seg(u,0.64,0.92));
  const cols=[RB.red,RB.teal,RB.blue];
  for(let i=0;i<3;i++){
    const off=i-1,y0=360+off*200;
    const p0=[-200,y0];
    const p1=[lerp(500+off*60,700-off*420,weave),lerp(y0-160*off,540+off*260,weave)];
    const p2=[lerp(1300-off*60,1200+off*380,weave),lerp(y0+160*off,540-off*260,weave)];
    const p3=[W+200,lerp(y0,540+off*40,weave)];
    const cx=W/2,cy=H/2;
    const kp=(p,k)=>[lerp(p[0],cx+Math.cos(k*2.1+i*2.1+u*0.6)*(150+knot*270),knot),
                     lerp(p[1],cy+Math.sin(k*2.1+i*2.1+u*0.6)*(120+knot*215),knot)];
    const q0=kp(p0,0),q1=kp(p1,1),q2=kp(p2,2),q3=kp(p3,3);
    const w=lerp(58,48,knot);
    ribbon([q0[0]+14,q0[1]+18],[q1[0]+14,q1[1]+18],[q2[0]+14,q2[1]+18],[q3[0]+14,q3[1]+18],w,'rgba(20,20,20,0.18)',0.6);
    ribbon(q0,q1,q2,q3,w,cols[i],0.96);
    ribbon(q0,q1,q2,q3,9,'rgba(255,255,255,0.45)',0.55);
  }
  if(u>0.64){
    const a=seg(u,0.64,0.82);
    for(let i=0;i<26;i++){
      const ph=i/26*TAU+u*1.2,rr=50+(i%3)*50+Math.sin(u*2+i)*28;
      disc(W/2+Math.cos(ph)*rr,H/2+Math.sin(ph)*rr*0.75,3,'#fff',0.7*a);
    }
  }
  txt('RIBBON / KNOT',1420,1000,34,RB.dark,seg(u,0.10,0.30),'right',800);
  txt('三股丝带 · 交织扭转成结 · Code to Video',1420,1042,20,RB.dark,seg(u,0.12,0.32),'right',500);
}
'''
build('sample_000204','RIBBON — 丝带编织','#EAE5DB','三股彩色丝带三幕：平行波动-交织扭转-聚拢成结，带投影高光',body204)

# ============ 207 折纸建构 · 30s ============
body207 = r'''
const D=30;
const PAPER=['#F2EDE4','#E8B04B','#D9534F','#4A90A4','#7B68A6','#8FBF7A'];
function proj(X,Y,Z,ry,rx,zoom){
  const cy=Math.cos(ry),sy=Math.sin(ry),x1=X*cy-Z*sy,z1=X*sy+Z*cy;
  const cx=Math.cos(rx),sx=Math.sin(rx),y1=Y*cx-z1*sx,z2=Y*sx+z1*cx;
  const f=1200/(1200+z2);
  return [W/2+x1*f*zoom,H/2+y1*f*zoom,z2];
}
function shadeFace(pts,col,z){
  x.save();x.globalAlpha=0.28;x.fillStyle='#000';x.beginPath();x.moveTo(pts[0][0]+26,pts[0][1]+30);
  for(let i=1;i<pts.length;i++)x.lineTo(pts[i][0]+26,pts[i][1]+30);x.closePath();x.fill();x.restore();
  const lit=clamp01(1+z/500);
  x.save();x.globalAlpha=1;x.fillStyle=col;x.beginPath();x.moveTo(pts[0][0],pts[0][1]);
  for(let i=1;i<pts.length;i++)x.lineTo(pts[i][0],pts[i][1]);x.closePath();x.fill();
  x.fillStyle='rgba(0,0,0,'+(0.38*(1-lit))+')';x.fill();
  x.strokeStyle='rgba(255,255,255,0.55)';x.lineWidth=2;x.stroke();x.restore();
}
function draw(t){
  const u=clamp01(t/D);
  fill('#141820');
  x.save();const g=x.createRadialGradient(W/2,H/2,80,W/2,H/2,700);
  g.addColorStop(0,'rgba(96,118,158,0.28)');g.addColorStop(1,'rgba(20,24,32,0)');
  x.fillStyle=g;x.fillRect(0,0,W,H);x.restore();
  const stage=u<1/3?0:(u<2/3?1:2),su=(u*3)%1;
  const fold=stage===0?easeInOut(seg(su,0.05,0.9)):1;
  const open=stage===0?0:(stage===1?easeInOut(seg(su,0.15,0.8))*0.45:0.45+easeInOut(seg(su,0.1,0.75))*0.55);
  const ry=stage===0?-0.2+su*0.2:(stage===1?0.2+su*1.4:1.6+su*2.2);
  const rx=stage===0?0.5:(0.35+0.18*Math.sin(su*TAU));
  const zoom=lerp(0.85,1.05,easeOut(seg(u,0,0.4)));
  const faces=[];
  for(let i=0;i<6;i++){
    const ang=i*TAU/6,flatR=260;
    const fp=[[0,0],[Math.cos(ang)*flatR,Math.sin(ang)*flatR],[Math.cos(ang+TAU/6)*flatR,Math.sin(ang+TAU/6)*flatR]];
    const fr=200+open*220,tipY=-120-open*160;
    const fp2=[[Math.cos(ang+TAU/12)*80,tipY,60],
               [Math.cos(ang)*fr,Math.sin(ang)*fr,0],
               [Math.cos(ang+TAU/6)*fr,Math.sin(ang+TAU/6)*fr,0]];
    const pts=[];
    for(let k=0;k<3;k++){
      const X=lerp(fp[k][0],fp2[k][0],fold),Y=lerp(fp[k][1],fp2[k][1],fold),Z=lerp(0,fp2[k][2],fold);
      pts.push(proj(X,Y,Z,ry,rx,zoom));
    }
    const z=(pts[0][2]+pts[1][2]+pts[2][2])/3;
    faces.push({pts,z,col:PAPER[i%PAPER.length]});
  }
  faces.sort((a,b)=>b.z-a.z);
  for(const f of faces)shadeFace(f.pts,f.col,f.z);
  txt(['01','02','03'][stage],120,H-120,180,'rgba(255,255,255,0.09)',1,'left',900);
  txt(['NET / FOLD','TURN / REVEAL','BLOOM / FORM'][stage],100,110,52,'#F2EDE4',1,'left',900);
  txt('折纸建构 · 平面到立体的折叠过程 · Code to Video',104,166,22,'#B9C6D8',1,'left',500);
}
'''
build('sample_000207','ORIGAMI — 折纸建构','#141820','折纸建构三幕：平面网格折起-旋转外翻-组合成花，带投影明暗与折痕',body207)
