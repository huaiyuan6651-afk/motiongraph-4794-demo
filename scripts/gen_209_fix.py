# -*- coding: utf-8 -*-
"""重写 000209：分形树（修正版，固定6层迭代，逐层生长）"""
import os, re
ROOT = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(ROOT, 'gen_demos_a.py'), encoding='utf-8').read()
ENGINE = re.search(r"ENGINE = r'''(.*?)'''", src, re.S).group(1)
HEAD = re.search(r"HEAD = '''(.*?)'''", src, re.S).group(1)

body = r'''
const D=60;
// 固定层级的树，每层按 layerGrow 比例生长；不依赖递归深度门控
function drawTree(su,md,col,sway,growth){
  const segs=[];
  // 迭代构建 2^md 条枝的路径
  function walk(x,y,len,ang,depth,path){
    if(depth>md)return;
    const x1=x+Math.cos(ang+sway*depth)*len, y1=y+Math.sin(ang+sway*depth)*len;
    segs.push({x0:x,y0:y,x1:x1,y1:y1,d:depth});
    // 分枝角随层级递减，深层更收敛，形成自然树冠而非摊平扇形
    const spread=(0.62/(1+depth*0.35))+0.04*Math.sin(depth*1.1+su*3);
    walk(x1,y1,len*0.78,ang-spread,depth+1,path);
    walk(x1,y1,len*0.78,ang+spread,depth+1,path);
  }
  walk(W/2,1000,265,-Math.PI/2,0,[]);
  // 每条枝按 层进度 生长：layerP(d) = clamp(su*1.5 - d*0.13, 0,1)
  for(const s of segs){
    const lp=clamp01(growth*2.1 - s.d*0.13);
    if(lp<=0)continue;
    const ex=lerp(s.x0,s.x1,lp), ey=lerp(s.y0,s.y1,lp);
    x.save();x.globalAlpha=0.85;x.strokeStyle=col;
    x.lineWidth=Math.max(1.2,(md-s.d)*1.5);x.lineCap='round';
    x.beginPath();x.moveTo(s.x0,s.y0);x.lineTo(ex,ey);x.stroke();x.restore();
    // 末端叶点
    if(s.d===md&&lp>0.9){glow(ex,ey,10,col,0.5);disc(ex,ey,2.2,'#fff',0.8);}
  }
}
function draw(t){
  const u=clamp01(t/D);
  fill('#0A1410');
  const st=Math.min(3,Math.floor(u*4)),su=(u*4)%1;
  const md=[3,5,6,7][st];
  const pal=['#4ADE80','#22D3EE','#A3E635','#FDE047'];
  const col=pal[st];
  glow(W/2,1010,520,'#1a5',0.10);
  const sway=st===3?0.05*Math.sin(su*TAU*2):0.02*Math.sin(su*TAU);
  // 前3章按 su 生长，第4章固定满树（1.0）只做摇摆
  const growth=st===3?1.0:(0.25+su*0.6);
  drawTree(su,md,col,sway,growth);
  const names=['TRUNK / SEED','BRANCH / GROW','CANOPY / LEAF','SWAY / WIND'];
  txt(names[st],100,110,50,'#eaffe9',seg(su,0,0.12)*0.95,'left',900);
  txt('分形生长 · 递归树 · 程序化动效',104,166,22,col,seg(su,0,0.12)*0.8,'left',500);
  chapterLabel(['CH.1 SEED','CH.2 GROW','CH.3 LEAF','CH.4 WIND'][st],st,4);
}
'''

html = HEAD.format(title='FRACTAL — 分形生长动效', bg='#0A1410',
                   sid='sample_000209', desc='四幕递归树生长：主干-分枝-树冠-风中摇曳（固定6层迭代逐层生长）') + ENGINE + '\n' + body + '\nwindow.seekTo=draw;draw(0);\n</script></body></html>\n'
d = os.path.join(ROOT, 'sample_000209', 'project')
os.makedirs(d, exist_ok=True)
open(os.path.join(d, 'index.html'), 'w', encoding='utf-8').write(html)
print('REBUILT 000209', len(html), 'chars')
