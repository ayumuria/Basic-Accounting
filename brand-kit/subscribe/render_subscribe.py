from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import subprocess, math, os, json, sys
root=Path(__file__).resolve().parent
colors={'Physics':('#061A2D','#26DDF1','#FFAC40'),'Math':('#2C123B','#FF806D','#FFC78A'),'PlayLab':('#151252','#72F3A5','#FFBD54')}
def font(names, size):
    roots = [
        Path('/usr/share/fonts'), Path('/usr/local/share/fonts'),
        Path.home()/'.local/share/fonts', Path.home()/'.fonts',
        Path('/Library/Fonts'), Path('/System/Library/Fonts'), Path.home()/'Library/Fonts',
    ]
    if os.environ.get('WINDIR'):
        roots.insert(0, Path(os.environ['WINDIR'])/'Fonts')
    if os.environ.get('LOCALAPPDATA'):
        roots.insert(0, Path(os.environ['LOCALAPPDATA'])/'Microsoft/Windows/Fonts')
    if os.environ.get('CTA_FONT_DIR'):
        roots.insert(0, Path(os.environ['CTA_FONT_DIR']).expanduser())
    for name in names:
        for base in roots:
            found=next((p for p in base.rglob(name) if p.is_file()),None) if base.is_dir() else None
            if found:
                return ImageFont.truetype(str(found),size)
        try:
            return ImageFont.truetype(name,size)
        except OSError:
            pass
    return ImageFont.load_default(size=size)

headline_names=('Montserrat_700Bold.ttf','Montserrat-Bold.ttf','Montserrat-Bold.otf','DejaVuSans-Bold.ttf','arialbd.ttf')
body_names=('Inter_400Regular.ttf','Inter-Regular.ttf','Inter-Regular.otf','DejaVuSans.ttf','arial.ttf')
main=font(headline_names,34)
small=font(body_names,18)
W,H,rate,count=624,168,24,96
def clip(val):return max(0,min(1,val))
def ease(val):return 1-(1-clip(val))**3
variants=json.loads((root/'curricula.json').read_text())
if len(sys.argv)>1 and sys.argv[1]=='--starter':
 variants=[v for v in variants if (v[0],v[2]) in [('Physics','cambridge-igcse'),('Physics','sma-fase-f'),('Math','sd-fase-c'),('Math','cambridge-igcse'),('PlayLab','roblox-studio')]]
for brand,curr,key,accent,gold,lang in variants:
 base=colors[brand][0]
 to_rgb=lambda x: tuple(bytes.fromhex(x[1:]))
 c1,c2=to_rgb(accent),to_rgb(gold)
 gr=Image.new('RGBA',(W,H))
 g=ImageDraw.Draw(gr)
 for x in range(W):
  a=x/(W-1)
  g.line((x,0,x,H),fill=tuple(round(c1[k]*(1-a)+c2[k]*a) for k in range(3))+(255,))
 stroke=Image.new('L',(W,H)); sd=ImageDraw.Draw(stroke)
 sd.rounded_rectangle((15,16,608,145),radius=39,outline=255,width=5)
 gr.putalpha(stroke)
 subtitle=small
 while subtitle.getlength(curr)>325:
  subtitle=font(body_names,subtitle.size-1)

 icon=Image.open(root/(brand+'.png')).convert('RGBA').resize((88,88),Image.Resampling.LANCZOS)
 mask=Image.new('L',icon.size);ImageDraw.Draw(mask).ellipse((0,0,87,87),fill=255)
 icon.putalpha(mask)
 out=root/(brand+'-'+key+'-Subscribe.mov')
 c=['ffmpeg','-hide_banner','-loglevel','error','-y','-f','rawvideo','-pix_fmt','rgba','-s',f'{W}x{H}','-r',str(rate),'-i','-','-an','-c:v','qtrle','-pix_fmt','argb','-threads','1',str(out)]
 proc=subprocess.Popen(c,stdin=subprocess.PIPE)
 for i in range(count):
  t=i/rate
  card=Image.new('RGBA',(W,H));d=ImageDraw.Draw(card)
  d.rounded_rectangle((14,25,609,153),radius=39,fill=(0,0,0,125))
  d.rounded_rectangle((15,16,608,145),radius=39,fill=base)
  card.alpha_composite(gr)
  d.ellipse((37,33,134,130),fill=accent)
  card.alpha_composite(icon,(42,38))
  d.text((159,49),'Subscribe',font=main,fill='#FAFBFF',anchor='la')
  d.text((160,98),curr,font=subtitle,fill='#F0ECFA',anchor='la')
  d.ellipse((503,42,579,118),fill=accent)
  bell=Image.new('RGBA',(64,64));b=ImageDraw.Draw(bell)
  b.ellipse((16,10,48,42),fill=base)
  b.polygon([(17,26),(16,38),(10,45),(10,49),(54,49),(54,45),(48,38),(47,26)],fill=base)
  b.ellipse((27,51,37,61),fill=base)
  b.ellipse((29,7,35,16),fill=base)
  phase=max(0,t-1.0)
  angle=11*math.sin(phase*22)*math.exp(-phase*3.6) if t>=1.0 else 0
  bell=bell.rotate(angle,Image.Resampling.BICUBIC)
  card.alpha_composite(bell,(509,48))
  if 1.05<t<1.72:
   d.arc((486,32,593,128),196,235,fill=gold,width=3)
   d.arc((486,32,593,128),-55,-15,fill=gold,width=3)
  op=min(ease(t/.38),clip((4.0-t)/.45))
  card.putalpha(card.getchannel('A').point(lambda a:round(a*op)))
  frame=Image.new('RGBA',(W,H))
  frame.alpha_composite(card,(0,round((1-ease(t/.38))*15)))
  if i==32:
   bg=Image.new('RGBA',(W,H),'#B8ACCE')
   bg.alpha_composite(frame)
   bg.convert('RGB').save(root/(brand+'-'+key+'-preview.jpg'),quality=92)
  proc.stdin.write(frame.tobytes())
 proc.stdin.close()
 if proc.wait():raise SystemExit('Failed: '+brand)
 print(out.name, out.stat().st_size)
