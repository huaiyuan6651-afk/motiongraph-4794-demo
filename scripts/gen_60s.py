# -*- coding: utf-8 -*-
"""生成 3 组 60 秒动效：000208 极光流场 / 000209 分形生长 / 000210 音律几何。
   每组 4 章节 x 15 秒，主题/配色/视觉语言完全不同。复用 gen_demos_a 的 ENGINE/HEAD。"""
import os, re
ROOT = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(ROOT, 'gen_demos_a.py'), encoding='utf-8').read()
ENGINE = re.search(r"ENGINE = r'''(.*?)'''", src, re.S).group(1)
HEAD = re.search(r"HEAD = '''(.*?)'''", src, re.S).group(1)

def build(sid, title, bg, desc, body):
    html = HEAD.format(title=title, bg=bg, sid=sid, desc=desc) + ENGINE + '\n' + body + '\nwindow.seekTo=draw;draw(0);\n</script></body></html>\n'
    d = os.path.join(ROOT, sid, 'project')
    os.makedirs(d, exist_ok=True)
    open(os.path.join(d, 'index.html'), 'w', encoding='utf-8').write(html)
    print('BUILT', sid, len(html), 'chars')

# ===== 000208 极光流场：4幕（流线场→极光带→漩涡→星散） =====
body208 = r'''
const D=60;
const AUR=['#3DDC97','#22D3EE','#818CF8','#F472B6'];
function draw(t){
  const u=clamp01(t/D);
  fill('#050B14');
  const st=Math.min(3,Math.floor(u*4)),su=(u*4)%1;
  // 章节切换保持内容可见（下限0.55），避免无交叉过渡的黑场空镜
  const fade=0.55+0.45*Math.min(seg(su,0,0.06),seg(1-su,0,0.06));
  // 背景星
  for(let i=0;i<90;i++){const a=rnd(i,1)*W,b=rnd(i,2)*H;disc(a,b,1,'#9ab',0.1+0.2*Math.abs(Math.sin(u*3+i)));}
  x.save();x.globalAlpha=0.85;
  if(st===0){
    // 流线场：多层正弦流线横向推进
    for(let k=0;k<26;k++){
      const baseY=120+k*34, pts=[];
      for(let px=0;px<=W;px+=24){
        const py=baseY+Math.sin(px*0.004+u*2+k*0.35)*46+Math.sin(px*0.0015-u*1.2)*30;
        pts.push([px,py]);
      }
      trail(pts,AUR[k%4],2,0.35*fade);
    }
  } else if(st===1){
    // 极光带：窄辉光(0.15/60) + 清晰竖向骨架线，避免失焦重影
    for(let k=0;k<9;k++){
      const bx=180+k*190;
      const sway=Math.sin(u*2+k)*70;
      const spine=[];
      for(let j=0;j<16;j++){
        const py=140+j*52;
        const px=bx+sway*Math.sin(j*0.3+u*2);
        const col=AUR[(k+j)%4];
        glow(px,py,60,col,0.15*fade);
        spine.push([px,py]);
      }
      trail(spine,AUR[k%4],2.5,0.5*fade);
      for(let q=0;q<3;q++){
        const j=Math.floor((su*1.4+q/3*16)%16);
        disc(spine[j][0],spine[j][1],3.5,'#fff',0.8*fade);
      }
    }
  } else if(st===2){
    // 漩涡：粒子沿螺旋向心
    const cx=W/2,cy=H/2;
    glow(cx,cy,380,'#22D3EE',0.14*fade);
    for(let i=0;i<320;i++){
      const a=i*2.399+su*4;
      const rr=lerp(40,460,rnd(i,3))*(1-0.25*su);
      const px=cx+Math.cos(a)*rr, py=cy+Math.sin(a)*rr*0.7;
      disc(px,py,1.5+rnd(i,5)*2,AUR[i%4],0.5*fade);
    }
    x.save();x.globalAlpha=0.3*fade;x.strokeStyle='#22D3EE';x.lineWidth=2;
    for(let s=0;s<6;s++){x.beginPath();
      for(let k=0;k<100;k++){const a=k*0.12+su*3+s*1.0,rr=k*4.6;
        const px=cx+Math.cos(a)*rr,py=cy+Math.sin(a)*rr*0.7;k?x.lineTo(px,py):x.moveTo(px,py);}
      x.stroke();}
    x.restore();
  } else {
    // 星散：中心爆发向外
    const cx=W/2,cy=H/2;
    for(let i=0;i<280;i++){
      const a=rnd(i,7)*TAU, spd=0.3+rnd(i,8)*0.7;
      const rr=lerp(150,760,clamp01(su*spd*1.6));
      const px=cx+Math.cos(a)*rr,py=cy+Math.sin(a)*rr;
      const al=fade*(1-clamp01((rr-400)/400));
      glow(px,py,14,AUR[i%4],0.3*al);disc(px,py,2.5,AUR[i%4],al);
    }
  }
  x.restore();
  const names=['FLOW / FIELD','AURORA / VEIL','VORTEX / SPIRAL','DISPERSE / STARS'];
  const titleA=seg(u,0,0.02);
  txt(names[st],100,968,50,'#eaf6ff',titleA*0.95,'left',900);
  txt('极光流场 · 四幕程序化动效',104,1014,22,'#6fbfa8',titleA*0.8,'left',500);
  for(let i=0;i<4;i++) disc(1840,300+i*54,i===st?8:5,i<=st?'#22D3EE':'#345',i<=st?0.95:0.4);
}
'''
build('sample_000208','AURORA — 极光流场动效','#050B14','四幕：流线场-极光帘幕-粒子漩涡-星散，青蓝紫粉渐变',body208)

# ===== 000209 分形生长：4幕（主干→分枝→叶簇→全树摇曳） =====
body209 = r'''
const D=60;
function branch(x0,y0,len,ang,depth,maxDepth,u,wcol){
  if(depth>maxDepth||len<8)return;
  const grown=clamp01((u*maxDepth-depth)*1.4);
  if(grown<=0)return;
  const L=len*grown;
  const x1=x0+Math.cos(ang)*L,y1=y0+Math.sin(ang)*L;
  x.save();x.globalAlpha=0.9;x.strokeStyle=wcol;x.lineWidth=Math.max(1,maxDepth-depth)*1.6;x.lineCap='round';
  x.beginPath();x.moveTo(x0,y0);x.lineTo(x1,y1);x.stroke();x.restore();
  const spread=0.5+0.1*Math.sin(u*3+depth);
  branch(x1,y1,len*0.72,ang-spread,depth+1,maxDepth,u,wcol);
  branch(x1,y1,len*0.72,ang+spread,depth+1,maxDepth,u,wcol);
}
function draw(t){
  const u=clamp01(t/D);
  fill('#0A1410');
  const st=Math.min(3,Math.floor(u*4)),su=(u*4)%1;
  const depths=[3,5,6,6];
  const md=depths[st];
  const pal=['#4ADE80','#22D3EE','#A3E635','#FDE047'];
  const col=pal[st];
  // 地面微光
  glow(W/2,1010,520,'#1a5',0.10);
  const sway=st===3?0.06*Math.sin(su*TAU*2):0;
  x.save();x.translate(W/2,1010);
  x.rotate(sway);
  branch(0,0,230,-Math.PI/2,0,md,su,col);
  x.restore();
  // 生长粒子
  for(let i=0;i<40;i++){
    const px=W/2+(rnd(i,1)-.5)*700*(0.3+su);
    const py=1010-rnd(i,2)*700*su-40;
    glow(px,py,12,col,0.25*seg(su,0,0.3));disc(px,py,2,col,0.5);
  }
  const names=['TRUNK / SEED','BRANCH / GROW','CANOPY / LEAF','SWAY / WIND'];
  txt(names[st],100,110,50,'#eaffe9',seg(su,0,0.12)*0.95,'left',900);
  txt('分形生长 · 递归树 · 程序化动效',104,166,22,'#4ADE80',seg(su,0,0.12)*0.8,'left',500);
  chapterLabel(['CH.1 SEED','CH.2 GROW','CH.3 LEAF','CH.4 WIND'][st],st,4);
}
'''
build('sample_000209','FRACTAL — 分形生长动效','#0A1410','四幕递归树生长：主干-分枝-树冠-风中摇曳，绿到黄渐变',body209)

# ===== 000210 音律几何：4幕（节拍脉冲→同心圆→网格跃动→万花筒） =====
body210 = r'''
const D=60;
const GEOC=['#FF6B35','#FFD23F','#2EC4B6','#E63946'];
function draw(t){
  const u=clamp01(t/D);
  fill('#111318');
  const st=Math.min(3,Math.floor(u*4)),su=(u*4)%1;
  const beat=Math.abs(Math.sin(su*TAU*4));
  const cx=W/2,cy=H/2,col=GEOC[st];
  if(st===0){
    // 节拍脉冲：中心方块随节拍放大 + 放射线
    const s=140+beat*90;
    glow(cx,cy,320,col,0.2+0.15*beat);
    x.save();x.translate(cx,cy);x.rotate(su*0.5);
    rect(-s/2,-s/2,s,s,col,0.85);rect(-s/4,-s/4,s/2,s/2,'#111318',1);x.restore();
    for(let i=0;i<24;i++){const a=i/24*TAU;const r0=s*0.8,r1=r0+60*beat;
      line(cx+Math.cos(a)*r0,cy+Math.sin(a)*r0,cx+Math.cos(a)*r1,cy+Math.sin(a)*r1,col,3,0.7);}
  } else if(st===1){
    // 同心圆：多环随节拍呼吸
    for(let i=1;i<=12;i++){
      const r=i*54+beat*30*Math.sin(i*0.5+su*4);
      ring(cx,cy,r,GEOC[i%4],3,0.55);
    }
    glow(cx,cy,180,col,0.25+0.15*beat);disc(cx,cy,20+beat*12,'#fff',0.9);
  } else if(st===2){
    // 网格跃动：格子高度按节拍波浪
    const g=14,cw=W/g,ch=H/g;
    for(let r=0;r<g;r++)for(let c=0;c<g;c++){
      const wave=(Math.sin(c*0.5+r*0.4+su*TAU*3)+1)/2;
      const sz=(0.25+0.75*wave*beat)*cw*0.9;
      rect(c*cw+(cw-sz)/2,r*ch+(ch-sz)/2,sz,sz,GEOC[(r+c)%4],0.35+0.5*wave);
    }
  } else {
    // 万花筒：8 重对称几何
    x.save();x.translate(cx,cy);
    for(let k=0;k<8;k++){
      x.save();x.rotate(k/8*TAU+su*0.6);
      for(let i=1;i<=5;i++){
        const r=i*80+beat*24;
        x.save();x.globalAlpha=0.7;x.fillStyle=GEOC[i%4];
        x.beginPath();x.moveTo(r,0);x.lineTo(r+70,40);x.lineTo(r,-40);x.closePath();x.fill();x.restore();
      }
      x.restore();
    }
    glow(0,0,120,col,0.3+0.2*beat);disc(0,0,26,'#fff',0.9);
    x.restore();
  }
  const names=['PULSE / BEAT','RINGS / WAVE','GRID / BOUNCE','KALEIDO / SYM'];
  const ta=seg(su,0,0.12);
  txt('CH.0'+(st+1),W/2,96,30,col,ta,'center',700);
  txt(names[st],W/2,1010,50,'#f5f0e6',ta*0.95,'center',900);
  txt('音律几何 · 四幕节奏动效',W/2,1052,22,col,ta*0.8,'center',500);
}
'''
build('sample_000210','RHYTHM — 音律几何动效','#111318','四幕节奏几何：节拍脉冲-同心圆-网格跃动-万花筒',body210)
