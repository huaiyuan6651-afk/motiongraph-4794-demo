# -*- coding: utf-8 -*-
"""生成 000204(12s) + 000205/206/207(30s) 四个自包含动效 HTML。
   共用 ENGINE 绘图原语，各样例主题/配色/章节结构不同。"""
import os
ROOT = os.path.dirname(os.path.abspath(__file__))

ENGINE = r'''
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
function trail(pts,col,w,a){if(pts.length<2)return;x.save();x.globalAlpha=a===undefined?1:a;x.strokeStyle=col;x.lineWidth=w||2;x.lineJoin='round';x.lineCap='round';x.beginPath();x.moveTo(pts[0][0],pts[0][1]);for(let i=1;i<pts.length;i++)x.lineTo(pts[i][0],pts[i][1]);x.stroke();x.restore();}
function bez(p0,p1,p2,p3,t){const mt=1-t;return [mt*mt*mt*p0[0]+3*mt*mt*t*p1[0]+3*mt*t*t*p2[0]+t*t*t*p3[0],mt*mt*mt*p0[1]+3*mt*mt*t*p1[1]+3*mt*t*t*p2[1]+t*t*t*p3[1]];}
function chapterLabel(name,idx,total){
  const y=1010;
  rect(90,y-18,4,34,'#fff',.5);
  txt(name,110,y,26,'#fff',.8,'left',600);
  for(let i=0;i<total;i++) disc(1560+i*36,y,i===idx?'#fff':'#fff',i===idx?.95:.25,7);
}
'''

HEAD = '''<!DOCTYPE html><html lang="zh-CN"><head><meta charset="utf-8"><title>{title}</title>
<style>html,body{{margin:0;padding:0;background:{bg};overflow:hidden}}canvas{{display:block;width:1920px;height:1080px}}</style>
</head><body><canvas id="c" width="1920" height="1080"></canvas><script>
/* {sid} — {desc} 确定性逐帧，window.seekTo(t) */
'''

def build(sid, title, bg, desc, body):
    html = HEAD.format(title=title, bg=bg, sid=sid, desc=desc) + ENGINE + '\n' + body + '\nwindow.seekTo=draw;draw(0);\n</script></body></html>\n'
    d = os.path.join(ROOT, sid, 'project')
    os.makedirs(d, exist_ok=True)
    open(os.path.join(d, 'index.html'), 'w', encoding='utf-8').write(html)
    print('BUILT', sid, len(html), 'chars')

# ============ 000204 粒子轨道 · 12s ============
body204 = r'''
const D=12;
const COL=['#3DDC97','#FFD166','#FF4D8D'];
function draw(t){
  const u=clamp01(t/D);
  fill('#070B12');
  for(let i=0;i<110;i++){const a=rnd(i,1)*W,b=rnd(i,2)*H;disc(a,b,0.8+rnd(i,3)*1.4,'#8fb',0.12+0.28*Math.abs(Math.sin(u*TAU*2+i)));}
  const ci=easeOut(seg(u,0,0.18));
  glow(W/2,H/2,200*ci,'#0c8',0.3*ci);
  disc(W/2,H/2,24*ci,'#eafff8',ci);
  const ringsCfg=[[220,0.30,0.42,0],[350,-0.62,0.36,1],[470,0.85,0.30,2]];
  for(const [rad,tilt,squash,ci2] of ringsCfg){
    const rin=easeOut(seg(u,0.06+ci2*0.09,0.42+ci2*0.09));
    x.save();x.translate(W/2,H/2);x.rotate(tilt);
    x.save();x.scale(1,squash);ring(0,0,rad*rin,COL[ci2],2,0.28);x.restore();
    const n=26, spd=1.1+ci2*0.5;
    for(let i=0;i<n;i++){
      const ph=u*TAU*spd+i/n*TAU;
      const px=Math.cos(ph)*rad*rin, py=Math.sin(ph)*rad*rin*squash;
      glow(px,py,15,COL[ci2],0.35*rin);disc(px,py,3.2,COL[ci2],rin);
    }
    x.restore();
  }
  // 一颗彗星划过
  const cm=seg(u,0.55,0.92);
  if(cm>0&&cm<1){const cx=-200+cm*2400,cy=300+cm*420;trail([[cx-180,cy-60],[cx-90,cy-30],[cx,cy]],'#fff',4,0.8);glow(cx,cy,30,'#ffd',0.7);disc(cx,cy,6,'#fff',1);}
  txt('ORBITAL',100,110,58,'#eafff8',seg(u,0.4,0.7),'left',900);
  txt('程序化粒子轨道 · 多层旋转 · Code to Video',104,168,24,'#7fbfa8',seg(u,0.45,0.75),'left',500);
  chapterLabel('SINGLE SCENE / PARTICLE ORBIT',0,1);
}
'''
build('sample_000204','ORBITAL — 粒子轨道动效','#070B12','深空粒子轨道，三倾角的层叠环轨与彗星划过',body204)

# ============ 000205 点阵形变 · 30s ============
body205 = r'''
const D=30,N=16;
const PAL=['#FF3D81','#00E5FF','#FFE066'];
function shapes(i,u){
  const r=Math.floor(i/N),c=i%N;
  const gx=250+c*(1420/(N-1)),gy=170+r*(740/(N-1));
  const p0=[gx,gy+Math.sin(u*5+c*0.45+r*0.3)*26];
  const ang=i*0.31+u*1.8,rad=30+Math.sqrt(i)*10.5;
  const p1=[W/2+Math.cos(ang)*rad,H/2+Math.sin(ang)*rad*0.62];
  const a=i/N*TAU*3+u*0.9,rr=110+300*Math.abs(Math.sin(a*1.6));
  const p2=[W/2+Math.cos(a)*rr,H/2+Math.sin(a)*rr*0.86];
  // 第四形态：星芒（供第三幕持续 Morph，避免末段定格）
  const a2=i/N*TAU*5+u*0.5,rr2=170+280*Math.abs(Math.sin(a2*0.8));
  const p3=[W/2+Math.cos(a2)*rr2,H/2+Math.sin(a2)*rr2*0.9];
  return [p0,p1,p2,p3];
}
function draw(t){
  const u=clamp01(t/D);
  fill('#0D0A1B');
  const phase=u*3,ci=Math.min(2,Math.floor(phase)),pf=phase-ci;
  // 第三幕(ci=2)花瓣→星芒持续Morph；前两幕在幕初快速Morph
  const morph=ci===2?easeInOut(seg(pf,0.04,0.88)):seg(pf,0,0.28);
  const col=PAL[Math.min(2,ci)];
  // 背景辉光
  glow(W/2,H/2,420,col,0.10);
  const pts=[];
  for(let i=0;i<N*N;i++){
    const sh=shapes(i,u);
    const toIdx=ci+1; // 0→1→2→3(星芒)
    const from=sh[ci],to=sh[toIdx];
    const px=lerp(from[0],to[0],morph);
    const py=lerp(from[1],to[1],morph);
    pts.push([px,py]);
  }
  // 连线（网格感）
  x.save();x.globalAlpha=0.16;x.strokeStyle=col;x.lineWidth=1;
  x.beginPath();
  for(let r=0;r<N;r++)for(let c=0;c<N;c++){
    const i=r*N+c,p=pts[i];
    if(c<N-1){x.moveTo(p[0],p[1]);x.lineTo(pts[i+1][0],pts[i+1][1]);}
    if(r<N-1){x.moveTo(p[0],p[1]);x.lineTo(pts[i+N][0],pts[i+N][1]);}
  }
  x.stroke();x.restore();
  for(let i=0;i<pts.length;i++){
    const p=pts[i],sz=2+rnd(i,5)*2.4;
    glow(p[0],p[1],9,col,0.3);disc(p[0],p[1],sz,'#fff',0.9);
  }
  const titles=['GRID / WAVE','SPIRAL / FLOW','PETAL / BLOOM'];
  const ta=seg(pf,0,0.15);
  txt(titles[ci],W/2,88,56,'#fff',ta,'center',900);
  txt('点阵形变 · 三幕连续 Morph',W/2,146,23,PAL[ci],ta,'center',500);
  const bw=180,bx=W/2-1.5*bw-18;
  for(let i=0;i<3;i++){
    rect(bx+i*(bw+18),1004,bw,6,i<=ci?PAL[ci]:'#4a4560',ta*(i===ci?0.95:0.4));
    txt(String(i+1).padStart(2,'0'),bx+i*(bw+18),1036,18,i<=ci?'#fff':'#6a6580',ta*0.8,'left',700);
  }
}
'''
build('sample_000205','MORPH — 点阵形变动效','#0D0A1B','256点阵在三幕间连续形变：网格波→螺旋→花瓣，带连线与辉光',body205)

# ============ 000206 数据流线 · 30s ============
body206 = r'''
const D=30;
const SRC=['#00D68F','#38BDF8','#FF8C42','#F472B6'];
function draw(t){
  const u=clamp01(t/D);
  fill('#061410');
  // 背景细网格
  x.save();x.globalAlpha=.12;x.strokeStyle='#1c4';x.lineWidth=1;
  for(let gx=120;gx<W;gx+=120){x.beginPath();x.moveTo(gx,0);x.lineTo(gx,H);x.stroke();}
  for(let gy=90;gy<H;gy+=90){x.beginPath();x.moveTo(0,gy);x.lineTo(W,gy);x.stroke();}
  x.restore();
  const N=5;
  const flows=[];
  for(let i=0;i<N;i++){
    const sy=200+i*165;
    const p0=[100,sy],p1=[620,sy+(rnd(i,1)-.5)*180];
    const p2=[1300,sy+(rnd(i,2)-.5)*240],p3=[1820,540+(i-(N-1)/2)*70];
    flows.push([p0,p1,p2,p3,SRC[i%SRC.length]]);
  }
  // 阶段：0-10 流线生长，10-20 节点脉冲，20-30 粒子奔跑
  const stage=u<1/3?0:(u<2/3?1:2),su=(u*3)%1;
  // 流线全程常驻满幅（章节切换不缩回零点），首幕仅做一次生长入场
  const grow=stage===0?easeOut(seg(su,0,0.75)):1;
  for(let i=0;i<flows.length;i++){
    const [p0,p1,p2,p3,col]=flows[i];
    const pts=[];for(let k=0;k<=60;k++)pts.push(bez(p0,p1,p2,p3,k/60*grow));
    trail(pts,col,3,0.35);
    // 端点节点
    glow(p0[0],p0[1],26,col,0.5);disc(p0[0],p0[1],8,col,1);
    glow(p3[0],p3[1],26,col,0.5);disc(p3[0],p3[1],8,col,1);
    // 粒子奔跑
    if(stage>=1){
      const pn=6;
      for(let j=0;j<pn;j++){
        const ph=(su*1.4+j/pn+i*0.13)%1;
        const p=bez(p0,p1,p2,p3,ph);
        glow(p[0],p[1],16,col,0.6);disc(p[0],p[1],4,'#fff',1);
      }
    }
    // 节点脉冲
    if(stage===1){
      const pulse=0.5+0.5*Math.sin(su*TAU*3+i);
      ring(p3[0],p3[1],18+pulse*26,col,4,0.7*(1-pulse*0.6));
      ring(p3[0],p3[1],10+((1-pulse))*30,col,2,0.4*pulse);
      for(let q=0;q<3;q++){
        const ph=(su*1.2+q/3+i*0.11)%1;
        const pp=bez(p0,p1,p2,p3,ph);
        ring(pp[0],pp[1],12,col,2,0.45);
        disc(pp[0],pp[1],5,'#fff',0.9);
      }
    }
  }
  // 数据标签
  if(stage===2){
    for(let i=0;i<flows.length;i++){
      const p=bez(flows[i][0],flows[i][1],flows[i][2],flows[i][3],0.5);
      const val=Math.floor(seg(su,0.1+i*0.05,0.7)*9000+1000);
      txt(val.toLocaleString('en-US'),p[0],p[1]-20,22,'#eafff6',seg(su,0.15,0.5),'center',700);
    }
  }
  const titleA=seg(u,0,0.03);
  txt(['STREAM / BUILD','PULSE / NODE','FLOW / PACKETS'][stage],1820,110,52,'#eafff6',titleA,'right',900);
  txt('数据流线 · 桑基式汇聚',1816,166,22,'#4fd6a8',titleA,'right',500);
  for(let i=0;i<3;i++) rect(1820-i*54,1006,42,6,i<=stage?'#4fd6a8':'#2c5548',titleA*(i===stage?0.95:0.4));
}
'''
build('sample_000206','FLOW — 数据流线动效','#061410','五条贝塞尔流线汇聚：生长→节点脉冲→粒子奔跑与数据标签',body206)

# ============ 000207 折纸空间 · 30s（v2 修正版） ============
body207 = r'''
const D=30;
const FACE=['#D96C5B','#2E4057','#F2C14E','#5B8E7D','#6A4C93','#C1575B'];
function proj(X,Y,Z,ry,rx,scale){
  const cy=Math.cos(ry),sy=Math.sin(ry);
  const x1=X*cy-Z*sy, z1=X*sy+Z*cy;
  const cx=Math.cos(rx),sx=Math.sin(rx);
  const y1=Y*cx-z1*sx, z2=Y*sx+z1*cx;
  const f=1100/(1100+z2);
  return [W/2+x1*f*scale, H/2+y1*f*scale, z2];
}
function cubeFaces(a){
  const h=a/2;
  return [
    [[-h,-h,h],[h,-h,h],[h,h,h],[-h,h,h]],
    [[h,-h,-h],[-h,-h,-h],[-h,h,-h],[h,h,-h]],
    [[-h,-h,-h],[-h,-h,h],[-h,h,h],[-h,h,-h]],
    [[h,-h,h],[h,-h,-h],[h,h,-h],[h,h,h]],
    [[-h,h,h],[h,h,h],[h,h,-h],[-h,h,-h]],
    [[-h,-h,-h],[h,-h,-h],[h,-h,h],[-h,-h,h]]
  ];
}
function netPos(fi,corner){
  const C=250;
  const centers=[[0,0],[2*C,0],[-C,0],[C,0],[0,-C],[0,C]];
  const local=[[-125,-125],[125,-125],[125,125],[-125,125]];
  return [centers[fi][0]+local[corner][0], centers[fi][1]+local[corner][1], 0];
}
function face(pts,col,a){
  x.save();x.globalAlpha=a;x.fillStyle=col;x.strokeStyle='#24303a';x.lineWidth=2.5;
  x.beginPath();x.moveTo(pts[0][0],pts[0][1]);
  for(let i=1;i<pts.length;i++)x.lineTo(pts[i][0],pts[i][1]);
  x.closePath();x.fill();x.stroke();x.restore();
}
function draw(t){
  const u=clamp01(t/D);
  fill('#EFE9DE');
  const stage=u<1/3?0:(u<2/3?1:2),su=(u*3)%1;
  const fold=stage===0?0:(stage===1?easeInOut(seg(su,0.02,0.78)):1);
  const ry=stage===0?-0.3+su*0.25:(stage===1?-0.55+fold*0.55:0.55+su*TAU*0.9);
  const rx=stage===2?0.32+0.10*Math.sin(su*TAU):0.0;
  const faces=cubeFaces(300);
  const items=[];
  for(let f=0;f<6;f++){
    const folded=faces[f].map(p=>proj(p[0],p[1],p[2],ry,rx,1));
    const flat=faces[f].map((p,k)=>{const np=netPos(f,k);return proj(np[0],np[1],np[2],ry,rx,0.9);});
    const pts=folded.map((p,k)=>[lerp(flat[k][0],p[0],fold),lerp(flat[k][1],p[1],fold),p[2]]);
    const z=pts.reduce((s,p)=>s+p[2],0)/4;
    items.push({pts,z,col:FACE[f]});
  }
  items.sort((a,b)=>b.z-a.z);
  for(const it of items) face(it.pts,it.col,1);
  for(const it of items) for(const p of it.pts) disc(p[0],p[1],3,'#fff',0.8);
  txt(['NET / UNFOLD','FOLD / FORM','TURN / VIEW'][stage],100,110,52,'#2b2b2b',1,'left',900);
  txt('折纸空间 · 平面展开到立体折叠 · 程序化动效',104,166,22,'#7a5a4a',1,'left',600);
  chapterLabel(['CH.1 UNFOLD','CH.2 FOLD','CH.3 TURN'][stage],stage,3);
}
'''
build('sample_000207','ORIGAMI — 折纸空间动效','#EFE9DE','立方体展开图三幕折叠为立体并旋转，深度排序+顶点描点',body207)
