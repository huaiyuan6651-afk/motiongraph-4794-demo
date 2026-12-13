# -*- coding: utf-8 -*-
"""重写 000207：折纸风车（2D 平面折叠，稳定不穿帮）"""
import os, re
ROOT = os.path.dirname(os.path.abspath(__file__))

# 复用 gen_demos_a.py 的 ENGINE 与 HEAD
src = open(os.path.join(ROOT, 'gen_demos_a.py'), encoding='utf-8').read()
m_engine = re.search(r"ENGINE = r'''(.*?)'''", src, re.S)
m_head = re.search(r"HEAD = '''(.*?)'''", src, re.S)
ENGINE = m_engine.group(1)
HEAD = m_head.group(1)

body = r'''
const D=30;
const PETAL=['#C1575B','#E39A3B','#2E4057','#5B8E7D','#6A4C93','#D96C5B'];
// 折纸风车：6 片三角形绕中心，随 fold 从平铺向内折起（2D 缩放模拟），整体旋转
function draw(t){
  const u=clamp01(t/D);
  fill('#EFE9DE');
  const stage=u<1/3?0:(u<2/3?1:2),su=(u*3)%1;
  const open=stage===0?easeInOut(seg(su,0.05,0.8)):(stage===1?1-easeInOut(seg(su,0.1,0.8)):1);
  const spin=(stage===2? su*TAU*0.75 : (stage===0? su*0.4 : 0.4+su*0.3));
  const cx=W/2,cy=H/2+30, R=330;
  glow(cx,cy,300,'#C9A',0.08);
  x.save();x.translate(cx,cy);x.rotate(spin);
  const N=6;
  for(let i=0;i<N;i++){
    const a=i/N*TAU;
    const ca=Math.cos(a),sa=Math.sin(a);
    // 每片：两个外顶点 + 中心，折起时外顶点沿半径缩放并轻微错位
    const fr=lerp(0.42,1,open);
    const jitter=Math.sin(a*3+u*4)*30*(1-open);
    const p1=[ca*R*fr - sa*90, sa*R*fr + ca*90];
    const p2=[ca*R*fr + sa*90, sa*R*fr - ca*90];
    const tip=[ca*140+jitter, sa*140];
    x.save();x.globalAlpha=1;x.fillStyle=PETAL[i];x.strokeStyle='#2a2f38';x.lineWidth=3;
    x.beginPath();x.moveTo(0,0);x.lineTo(p1[0],p1[1]);x.lineTo(tip[0],tip[1]);x.lineTo(p2[0],p2[1]);x.closePath();
    x.fill();x.stroke();x.restore();
    // 折痕
    x.save();x.globalAlpha=.5;x.strokeStyle='#fff';x.lineWidth=1.5;
    x.beginPath();x.moveTo(0,0);x.lineTo(tip[0],tip[1]);x.stroke();x.restore();
  }
  // 中心圆
  disc(0,0,54,'#EFE9DE',1);ring(0,0,54,'#2a2f38',3,1);
  glow(0,0,40,'#E39A3B',0.5);disc(0,0,18,'#E39A3B',1);
  x.restore();
  txt(['BLOOM / OPEN','FOLD / CLOSE','SPIN / VIEW'][stage],100,110,52,'#2b2b2b',1,'left',900);
  txt('折纸风车 · 六片折叠 · 程序化动效',104,166,22,'#7a5a4a',1,'left',600);
  chapterLabel(['CH.1 OPEN','CH.2 FOLD','CH.3 SPIN'][stage],stage,3);
}
'''

html = HEAD.format(title='FOLD — 折纸风车动效', bg='#EFE9DE',
                   sid='sample_000207', desc='六片折纸风车：展开-折叠-旋转，带折痕与中心发光') + ENGINE + '\n' + body + '\nwindow.seekTo=draw;draw(0);\n</script></body></html>\n'
d = os.path.join(ROOT, 'sample_000207', 'project')
os.makedirs(d, exist_ok=True)
open(os.path.join(d, 'index.html'), 'w', encoding='utf-8').write(html)
print('REBUILT 000207', len(html), 'chars')
