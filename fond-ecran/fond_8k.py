# Fonds d'écran EAL FIT. Usage : fond_8k.py photo.png detourage.png logo.png dossier largeur (3543 = 8K, 3543 x 7680)
import sys,cv2,numpy as np
from PIL import Image
Image.MAX_IMAGE_PIXELS=None
photo,cut,logo,out,W=sys.argv[1:5]+[int(sys.argv[5])]
H=round(W*7680/3543);k=W/1290;f32='float32';rng=np.random.default_rng(3)
def blur(a,s):
    d=max(1,int(s/4));h,w=a.shape[:2]
    if d>1:a=cv2.resize(a,(max(2,w//d),max(2,h//d)),interpolation=cv2.INTER_AREA)
    a=cv2.GaussianBlur(a,(0,0),s/d);return cv2.resize(a,(w,h),interpolation=cv2.INTER_CUBIC) if d>1 else a
def rgba(p):
    a=np.asarray(Image.open(p).convert('RGBA')).astype(f32)/255;return a[...,:3],a[...,3]
def halo(cx,cy,rx,ry):
    yy,xx=np.mgrid[0:H//8,0:W//8].astype(f32)*8/k;g=np.exp(-(((xx-cx)/rx)**2+((yy-cy)/ry)**2));return cv2.resize(g,(W,H),interpolation=cv2.INTER_CUBIC)[...,None]
OR=np.array([1,.40,.03],f32)
def studio(cx,cy,force,tubes):
    b=np.full((H,W,3),.022,f32)+halo(cx,cy,820,1050)*np.array([.20,.20,.215],f32)+halo(cx,cy,430,560)*np.array([.20,.19,.185],f32)*force
    for x0,y0,x1,y1,e,g in tubes:
        m=np.zeros((H,W),f32);sh=4
        cv2.line(m,(int(x0*k*16),int(y0*k*16)),(int(x1*k*16),int(y1*k*16)),1,max(1,int(e*k)),cv2.LINE_AA,sh)
        m=cv2.GaussianBlur(m,(0,0),.8*k)
        b+=(blur(m,70*k)*3.2*g)[...,None]*OR+(blur(m,16*k)*1.1*g)[...,None]*OR
        b=b*(1-m[...,None])+m[...,None]*np.array([1,.62,.28],f32)*min(1,g+.25)
    return b
def pose(b,p,x,y,w,ombre=True):
    c,a=rgba(p);n=int(w*k);h=round(n*c.shape[0]/c.shape[1]);c=cv2.resize(c*a[...,None],(n,h),interpolation=cv2.INTER_AREA);a=cv2.resize(a,(n,h),interpolation=cv2.INTER_AREA)[...,None]
    X,Y=int(x*k),int(y*k);b[Y:Y+h,X:X+n]=b[Y:Y+h,X:X+n]*(1-a)+c;return b
def fini(b,nom):
    b=np.clip(b,0,1)
    b+=rng.normal(0,.0045,(H,W,1)).astype(f32)
    Image.fromarray((np.clip(b,0,1)*255+.5).astype('uint8')).save(f'{out}/{nom}',quality=94,subsampling=0,dpi=(460,460))
# --- photo ---
c=np.asarray(Image.open(photo).convert('RGB')).astype(f32)/255
a=np.asarray(Image.open(cut).crop((0,64,907,1700)))[...,3].astype(f32)/255
PW,PX,PY=1010,280,742;n=int(PW*k);h=round(n*1636/907)
c=cv2.resize(c,(n,h),interpolation=cv2.INTER_AREA if n<c.shape[1] else cv2.INTER_LANCZOS4)
a=cv2.resize(a,(n,h),interpolation=cv2.INTER_CUBIC);r=n/907
a=cv2.GaussianBlur(np.pad(a,((0,60),(60,60)),'edge'),(0,0),.9*r)[:h,60:60+n];a=np.clip((a-.52)/.36,0,1);a=a*a*(3-2*a)
# lumière : ombres ouvertes, micro-contraste, couleur de peau conservée
Y=c@np.array([.299,.587,.114],f32);base=blur(Y,22*k)
q=np.clip((.42-base)/.24,0,1);Y2=np.clip(Y,1e-3,1)**(1-.13*q);Y2=Y2+(Y-base)*.16;Y2=Y2-.02*(1-Y2)
c=np.clip(c*(np.clip(Y2,0,1.1)/np.maximum(Y,1e-3))[...,None],0,1)
# logo sur le maillot
L,LA=rgba(logo);Lp=np.dstack([L*LA[...,None],LA]);sc=172*r/Lp.shape[1];t=np.deg2rad(-4)
M=np.array([[np.cos(t)*sc,-np.sin(t)*sc,0],[np.sin(t)*sc,np.cos(t)*sc,0]],f32);M[:,2]=np.array([794,822],f32)*r-M[:,:2]@np.array([Lp.shape[1]/2,Lp.shape[0]/2],f32)
if sc<.8:Lp=cv2.GaussianBlur(Lp,(0,0),.45/sc)
P=cv2.warpAffine(Lp,M.astype(f32),(n,h));lum=blur(c.mean(2),5*k);ref=np.median(lum[int(790*r):int(855*r),int(710*r):int(880*r)])
sh=np.clip(.9*(1+.4*(lum/ref-1)),.7,1)[...,None];A=P[...,3:]*.97;c=c*(1-A)+P[...,:3]*sh*.97
# lumière de contour, à l'intérieur de la silhouette
pad=np.pad(a,((0,0),(0,int(80*k))),'edge')
bord=np.clip(1-blur(pad,9*k)[:,:n],0,1)**1.5*a;bord2=np.clip(1-blur(pad,30*k)[:,:n],0,1)**2*a
xx=np.linspace(1,.25,n,dtype=f32)[None];c=1-(1-c)*(1-(bord*xx*.85)[...,None]*np.array([1,.56,.24],f32))*(1-(bord2*xx*.5)[...,None]*np.array([1,.45,.1],f32))
b=studio(790,1330,1,[(60,2230,452,870,9,1),(1118,1290,1236,880,6,.8)])
X,Yy=W-n,int(PY*k);hh=min(h,H-Yy);b[Yy:Yy+hh,X:]=b[Yy:Yy+hh,X:]*(1-a[:hh,:,None])+c[:hh]*a[:hh,:,None]
yy=np.linspace(0,2796,H,dtype=f32);u=np.clip((yy-2235)/215,0,1);u=u*u*(3-2*u);b=b*(1-u[:,None,None])+.022*u[:,None,None]
b=pose(b,logo,335,2424,620);fini(b,'fond-verrouillage-eal-fit-8k.jpg');del b,c
b=studio(645,1330,.55,[(48,1720,278,920,8,.8),(1012,1770,1242,970,8,.8)]);b=pose(b,logo,255,1262,780);fini(b,'fond-accueil-eal-fit-8k.jpg')
