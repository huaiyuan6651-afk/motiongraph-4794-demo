# -*- coding: utf-8 -*-
"""组装 10 组 demo 成交付结构，写 metadata.jsonl，并自检。
   4x12s(000201-204) + 3x30s(000205-207) + 3x60s(000208-210)"""
import os, json, shutil, subprocess, sys
sys.stdout.reconfigure(encoding='utf-8')
ROOT = os.path.dirname(os.path.abspath(__file__))

# (sample_id, title, duration, style_desc, tags, palette_sig)
SPECS = [
 ('sample_000201','KONSTRUKT — 构成主义拼贴','构成主义动态拼贴：几何元素飞入-重组-聚合为海报，逐字大字标题',['geometry','constructivism','collage'],'paper/red/blue/yellow'),
 ('sample_000202','PULSE — 数据可视化','深色仪表盘：柱状/折线/指标卡生长，数字滚动，光点游走',['data-viz','dashboard'],'dark/cyan/magenta'),
 ('sample_000203','TYPE IN MOTION — 动态排版','深灰底+奶油白/橘，逐字揭示、字距收缩、滚动文字带',['typography','kinetic'],'charcoal/cream/orange'),
 ('sample_000204','RIBBON — 丝带编织','三股彩色丝带：平行波动-交织扭转-聚拢成结，带投影高光',['ribbon','weave'],'warmgray/red/teal/blue'),
 ('sample_000205','MORPH — 点阵形变','256点阵三幕连续Morph：网格波→螺旋→花瓣，带连线辉光',['morph','pointcloud'],'purple/pink/cyan/yellow'),
 ('sample_000206','FLOW — 数据流线','五条贝塞尔流线汇聚：生长→节点脉冲→粒子奔跑与数据标签',['flow','sankey'],'darkgreen/multi'),
 ('sample_000207','ORIGAMI — 折纸建构','折纸建构三幕：平面网格折起-旋转外翻-组合成花，带投影明暗与折痕',['origami','construct'],'darkstage/multi-pastel'),
 ('sample_000208','AURORA — 极光流场','四幕：流线场→极光帘幕→粒子漩涡→星散',['aurora','vortex'],'navy/aurora-multicolor'),
 ('sample_000209','FRACTAL — 分形生长','四幕递归树：主干→分枝→树冠→风中摇曳',['fractal','tree'],'darkgreen/lime'),
 ('sample_000210','RHYTHM — 音律几何','四幕节奏几何：节拍脉冲→同心圆→网格跃动→万花筒',['rhythm','kaleido'],'charcoal/warm'),
]
DUR = {'sample_000201':12,'sample_000202':12,'sample_000203':12,'sample_000204':12,
       'sample_000205':30,'sample_000206':30,'sample_000207':30,
       'sample_000208':60,'sample_000209':60,'sample_000210':60}

# 组装标准结构
for sid,_,_,_,_ in SPECS:
    src = os.path.join(ROOT, sid)
    dst = os.path.join(ROOT, 'data', sid)
    os.makedirs(os.path.join(dst, 'project'), exist_ok=True)
    shutil.copy2(os.path.join(src,'video.mp4'), os.path.join(dst,'video.mp4'))
    for f in os.listdir(os.path.join(src,'project')):
        shutil.copy2(os.path.join(src,'project',f), os.path.join(dst,'project',f))

# 写 metadata
lines=[]
for sid,title,style,tags,pal in SPECS:
    d=DUR[sid]; rec={
      'sample_id':sid,
      'video_path':f'data/{sid}/video.mp4','video_format':'mp4',
      'resolution':'1920x1080','fps':24,'duration':float(d),
      'project_path':f'data/{sid}/project/index.html','project_format':'html',
      'software':'Microsoft Edge 148 + Node.js 22 + FFmpeg 2025',
      'software_version':{'edge':'148','node':'22','playwright_core':'1.66.0','ffmpeg':'2025 (libx264)','render_script':'render.js / render_pipe.js (image2pipe)'},
      'render_type':'code_generated','data_source':'self_produced',
      'project_entry':f'data/{sid}/project/index.html',
      'assets_path':f'data/{sid}/project',
      'dependencies':'playwright-core 1.66.0 (npm), FFmpeg (libx264); 渲染依赖仅此两项。无第三方字体文件/图片/模型随包; 画面文字使用操作系统自带字体栈 (各组按设计选 Arial Black 或 Consolas 等, 均为系统字体, 非随包依赖); 全部图形元素由 Canvas 2D 程序化绘制',
      'render_config':f'逐帧确定性渲染: window.seekTo(t) 逐帧截图(1920x1080), FFmpeg -framerate 24 -c:v libx264 -crf 18 -pix_fmt yuv420p, {d*24} 帧/{d} 秒',
      'title':title,'category':'动态视觉动效 / Code to Video',
      'description':style,'tags':tags+['code-generated','1920x1080'],
      'remarks':f'视觉语言签名:{pal}。10组demo之一，与其余各组在配色/构图/主题/动效方式上互不重复。'
    }
    lines.append(json.dumps(rec,ensure_ascii=False))
os.makedirs(os.path.join(ROOT,'meta'),exist_ok=True)
open(os.path.join(ROOT,'meta','metadata.jsonl'),'w',encoding='utf-8').write('\n'.join(lines)+'\n')

def probe(p):
    out=subprocess.check_output(['ffprobe','-v','error','-select_streams','v:0',
      '-show_entries','stream=width,height,r_frame_rate,nb_frames,codec_name',
      '-show_entries','format=duration','-of','json',p],text=True)
    d=json.loads(out); st=d['streams'][0]
    return st['width'],st['height'],st['r_frame_rate'],int(st['nb_frames']),float(d['format']['duration'])

need=['sample_id','video_path','video_format','resolution','fps','duration','project_path','project_format','software','render_type','data_source']
ok=True
print('=== 10 组自检 ===')
for sid,title,_,_,_ in SPECS:
    vp=os.path.join(ROOT,'data',sid,'video.mp4')
    pp=os.path.join(ROOT,'data',sid,'project','index.html')
    w,h,fr,nf,dur=probe(vp)
    exp=DUR[sid]
    # 完整解码校验（抓坏帧）
    dec=subprocess.run(['ffmpeg','-v','error','-i',vp,'-f','null','-'],
                       capture_output=True,text=True)
    decode_ok=(dec.returncode==0 and dec.stderr.strip()=='')
    checks=[('文件',os.path.isfile(vp) and os.path.isfile(pp)),
            ('1080p',w==1920 and h==1080),('fps>=24',eval(fr)>=24),
            (f'时长={exp}',abs(dur-exp)<0.1),(f'帧数={exp*24}',nf==exp*24),
            ('完整解码无坏帧',decode_ok)]
    bad=[n for n,v in checks if not v]
    if bad: ok=False
    print('%-14s %-8s %dx%d %s %4d帧 %.1fs %s'%(sid,'PASS' if not bad else 'FAIL'+str(bad),w,h,fr,nf,dur,title[:24]))
# 风格唯一
sigs=[s[4] for s in SPECS]
print('\n配色签名唯一数:',len(set(sigs)),'/ 10')
if len(set(sigs))<10: ok=False
# metadata 行
ml=open(os.path.join(ROOT,'meta','metadata.jsonl'),encoding='utf-8').read().strip().split('\n')
print('metadata 行数:',len(ml))
if len(ml)!=10: ok=False
print('\n总检:','PASS' if ok else 'FAIL')
sys.exit(0 if ok else 1)
