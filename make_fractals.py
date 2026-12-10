# Makes the 9 light, bright fractal backdrops for the website (bg1.jpg - bg9.jpg). Run from the Website folder.
import numpy as np
from PIL import Image
W,H=1920,1080
def grid(cx,cy,scale):
    x=np.linspace(cx-scale,cx+scale,W); y=np.linspace(cy-scale*H/W,cy+scale*H/W,H)
    return x[None,:]+1j*y[:,None]
def escape(z,c,it,f=lambda z,c:z*z+c,bail=256):
    n=np.zeros(z.shape); alive=np.ones(z.shape,bool); zz=z.copy()
    for i in range(it):
        zz[alive]=f(zz[alive],c[alive] if np.ndim(c) else c)
        a=np.abs(zz); esc=alive&(a>bail)
        n[esc]=i+1-np.log2(np.log(a[esc])); alive&=~esc
    n[alive]=0; return n
def pal(t,stops):
    stops=np.array(stops)/255.0; k=len(stops)-1
    t=np.clip(t,0,1)*k; i=np.minimum(t.astype(int),k-1); f=(t-i)[...,None]
    return stops[i]*(1-f)+stops[i+1]*f
def save(rgb,name):
    Image.fromarray((np.clip(rgb,0,1)*255).astype(np.uint8)).save(name,quality=80,optimize=True,progressive=True); print(name)
def norm(n,gamma=0.5,inside=0.0):
    m=n>0; t=np.full(n.shape,inside); v=n[m]; t[m]=((v-v.min())/(v.max()-v.min()))**gamma; return t
SKY =[(236,246,255),(190,225,252),(70,175,235),(255,176,60),(255,110,90)]
SUN =[(255,249,236),(255,228,175),(252,172,70),(240,95,120),(130,70,190)]
MINT=[(238,252,247),(175,236,218),(40,190,170),(70,130,225),(252,200,60)]
LAV =[(247,242,255),(218,200,252),(150,115,232),(255,140,175),(255,212,95)]
PEACH=[(255,244,238),(255,205,185),(255,130,110),(60,170,220),(250,220,90)]
# 1 Mandelbrot seahorse valley
z=grid(-0.7436,0.1318,0.012); n=escape(np.zeros_like(z),z,400); save(pal(norm(n,0.45,0.1),SKY),'bg1.jpg')
# 2 Julia
z=grid(0,0,1.6); n=escape(z,np.full(z.shape,-0.8+0.156j),300); save(pal(norm(n,0.5,0.1),SUN),'bg2.jpg')
# 3 Burning Ship
z=grid(-1.755,-0.03,0.06); n=escape(np.zeros_like(z),z,300,f=lambda z,c:(np.abs(z.real)+1j*np.abs(z.imag))**2+c); save(pal(norm(n,0.5,0.1),LAV),'bg3.jpg')
# 4 Newton z^3-1
z=grid(0,0,1.3); zz=z.copy(); cnt=np.zeros(z.shape)
for i in range(40):
    zn=zz-(zz**3-1)/(3*zz**2+1e-12); cnt+=np.abs(zn-zz)>1e-3; zz=zn
ang=(np.angle(zz)+np.pi)/(2*np.pi)
base=pal(ang,[(225,243,255),(255,240,215),(240,228,255),(225,243,255)])
glow=np.clip(cnt/14,0,1)**1.4
edge=pal(glow,[(255,255,255),(90,190,235),(255,150,70),(235,80,130)])
save(base*(1-glow[...,None])+edge*glow[...,None],'bg4.jpg')
# 5 Julia spirals
z=grid(0,0,1.5); n=escape(z,np.full(z.shape,0.285+0.01j),350); save(pal(norm(n,0.6,0.1),MINT),'bg5.jpg')
# 6 Julia twin galaxies
z=grid(0,0,1.45); n=escape(z,np.full(z.shape,-0.7269+0.1889j),400); save(pal(norm(n,0.5,0.1),PEACH),'bg6.jpg')
# 7 Mandelbrot elephant valley
z=grid(0.2825,0.0105,0.008); n=escape(np.zeros_like(z),z,450); save(pal(norm(n,0.5,0.1),SUN),'bg7.jpg')
# 8 Julia dendrite
z=grid(0,0,1.6); n=escape(z,np.full(z.shape,-0.4+0.6j),300); save(pal(norm(n,0.55,0.1),SKY),'bg8.jpg')
# 9 Mandelbrot spiral
z=grid(-0.7453,0.1127,0.0065); n=escape(np.zeros_like(z),z,500); save(pal(norm(n,0.45,0.1),MINT),'bg9.jpg')
