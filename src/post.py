import numpy as np,sys
from PIL import Image,ImageFilter
W,H=int(sys.argv[1]),int(sys.argv[2]);OW,OH=int(sys.argv[3]),int(sys.argv[4]);out=sys.argv[5]
rng=np.random.default_rng(7)
exp={'sila':1.25,'moc':1.15,'symulacje':1.0,'taper':1.05,'forma':1.0}
for n in exp:
    a=np.fromfile(f'g_{n}.f32',np.float32).reshape(H,W)*exp[n]
    a=a*1.05;a=(a*(2.51*a+.03))/(a*(2.43*a+.59)+.14);a=np.clip(a,0,1)**(1/2.0)
    a=np.clip((a-.5)*1.22+.47,0,1)                                   # twardy papier
    im=Image.fromarray((a*255).astype(np.uint8)).resize((OW,OH),Image.LANCZOS)
    b=np.asarray(im,np.float32)/255
    glow=np.asarray(im.filter(ImageFilter.GaussianBlur(OW/70)),np.float32)/255
    b=np.clip(b+.16*np.clip(glow-.62,0,1),0,1)
    g=rng.normal(0,1,(OH,OW)).astype(np.float32);g=np.asarray(Image.fromarray(g).filter(ImageFilter.GaussianBlur(.75)) if False else Image.fromarray((g*32+128).clip(0,255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(.8)),np.float32)-128
    b=b+g/255*(.62*(b*(1-b)*4)**.6+.16)                               # ziarno mocniejsze w szarosciach
    yy,xx=np.mgrid[0:OH,0:OW];vg=1-.34*(((xx/OW-.5)*1.5)**2+((yy/OH-.5)*1.25)**2);b*=vg
    Image.fromarray((np.clip(b,0,1)*255).astype(np.uint8)).save(f'{out}{n}.png')
