# Makes the 9 fractal backdrops for the website (bg1.jpg - bg9.jpg). Run from the Website folder.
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
NAVY=[(6,12,26),(14,36,61),(30,80,120),(201,134,16),(250,220,140),(255,255,255)]
TEAL=[(4,10,22),(10,40,60),(20,120,140),(120,220,230),(240,250,255)]
VIOL=[(6,6,20),(30,20,70),(90,50,150),(201,134,16),(255,230,170)]
def save(rgb,name,dim=0.82):
    img=Image.fromarray((np.clip(rgb*dim,0,1)*255).astype(np.uint8))
    img.save(name,quality=78,optimize=True,progressive=True); print(name)
def norm(n,gamma=0.5):
    m=n>0; t=np.zeros_like(n); v=n[m]; t[m]=((v-v.min())/(v.max()-v.min()))**gamma; return t
# 1 Mandelbrot, seahorse valley
z=grid(-0.7436,0.1318,0.012); n=escape(np.zeros_like(z),z,400)
save(pal(norm(n,0.45),NAVY),'bg1.jpg')
# 2 Julia set
z=grid(0,0,1.6); n=escape(z,np.full(z.shape,-0.8+0.156j),300)
save(pal(norm(n,0.5),TEAL),'bg2.jpg')
# 3 Burning Ship
z=grid(-1.755,-0.03,0.06); n=escape(np.zeros_like(z),z,300,f=lambda z,c:(np.abs(z.real)+1j*np.abs(z.imag))**2+c)
save(pal(norm(n,0.5),VIOL),'bg3.jpg')
# 4 Newton fractal z^3-1, glowing boundaries
z=grid(0,0,1.3); zz=z.copy(); cnt=np.zeros(z.shape)
for i in range(40):
    zn=zz-(zz**3-1)/(3*zz**2+1e-12); cnt+=np.abs(zn-zz)>1e-3; zz=zn
ang=(np.angle(zz)+np.pi)/(2*np.pi)
base=pal(ang,[(10,40,70),(10,90,110),(150,95,15),(10,40,70)])
glow=np.clip(cnt/14,0,1)**1.6
save(base*0.25+pal(glow,[(0,0,0),(40,120,160),(230,170,60),(255,245,210)])*glow[...,None],'bg4.jpg')
# 5 Julia spirals
z=grid(0,0,1.5); n=escape(z,np.full(z.shape,0.285+0.01j),350)
save(pal(norm(n,0.6),NAVY),'bg5.jpg')
# 6 Julia twin galaxies
z=grid(0,0,1.45); n=escape(z,np.full(z.shape,-0.7269+0.1889j),400)
save(pal(norm(n,0.5),[(4,10,22),(10,40,60),(20,120,140),(201,134,16),(255,240,200)]),'bg6.jpg')
# 7 Mandelbrot, elephant valley
z=grid(0.2825,0.0105,0.008); n=escape(np.zeros_like(z),z,450)
save(pal(norm(n,0.5),VIOL),'bg7.jpg')
# 8 Julia dendrite
z=grid(0,0,1.6); n=escape(z,np.full(z.shape,-0.4+0.6j),300)
save(pal(norm(n,0.55),NAVY),'bg8.jpg')
# 9 Mandelbrot spiral, teal
z=grid(-0.7453,0.1127,0.0065); n=escape(np.zeros_like(z),z,500)
save(pal(norm(n,0.45),[(4,10,22),(10,40,60),(20,120,140),(120,220,230),(250,225,160)]),'bg9.jpg')
