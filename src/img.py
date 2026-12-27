from PIL import Image,ImageDraw,ImageFilter
import json,re,os
D=json.loads(re.search(r'const DROGA=(\[\[.*?\]\]);',open('app.js').read()).group(1))
o='/home/claude/trening/img/'
for n in 'sila moc symulacje taper forma'.split():
    im=Image.open(f'r_{n}.ppm').resize((1080,1717),Image.LANCZOS);im.save(o+n+'.webp',quality=80,method=6);print(n,os.path.getsize(o+n+'.webp')//1024,'KB')
    if n=='moc':m=im.copy()
d=ImageDraw.Draw(m)
d.line([tuple(p) for p in D],fill='#ffe7a3',width=5)
for i,(x,y) in enumerate(D):d.ellipse((x-10,y-10,x+10,y+10),fill='#fff');d.text((x+14,y-6),str(i),fill='red')
a=Image.new('RGB',(1640,1300));a.paste(m.resize((818,1300)),(0,0));a.paste(Image.open(o+'sila.webp').crop((130,250,950,1550)),(820,0));a.save('p.png')
