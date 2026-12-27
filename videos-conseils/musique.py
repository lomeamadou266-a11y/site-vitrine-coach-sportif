# Musique originale (kalimba, basse, percussions façon sabar) : python musique.py sortie.wav durée bascule
import numpy as np,wave,sys
sr=48000;D=float(sys.argv[2]);X=float(sys.argv[3]);n=int(sr*D);r=np.random.default_rng(5);L=np.zeros(n+sr*4);R=L.copy();hz=lambda m:440*2**((m-69)/12)
def put(x,t0,g,p=.5):
    i=max(0,int(t0*sr));x=x[:max(0,len(L)-i)];L[i:i+len(x)]+=x*g*np.cos(p*np.pi/2);R[i:i+len(x)]+=x*g*np.sin(p*np.pi/2)
def kal(m):
    k=np.arange(int(sr*1.3))/sr;f=hz(m);return(np.sin(2*np.pi*f*k)*np.exp(-k*4)+.35*np.sin(2*np.pi*f*2.76*k)*np.exp(-k*11)+.2*np.sin(4*np.pi*f*k)*np.exp(-k*7))*np.minimum(1,k/.003)
def bas(m):k=np.arange(int(sr*.5))/sr;return(np.sin(2*np.pi*hz(m)*k)+.25*np.sin(4*np.pi*hz(m)*k))*np.exp(-k*5)*np.minimum(1,k/.006)
def tam(f,d,b):k=np.arange(int(sr*.3))/sr;return np.sin(2*np.pi*(f*k+f*.35*(1-np.exp(-k*40))/40))*np.exp(-k*d)+b*r.standard_normal(len(k))*np.exp(-k*90)
def sh():k=np.arange(int(sr*.07))/sr;return np.diff(r.standard_normal(len(k)+1))*np.exp(-k*60)
s=60/104/4;pas=int((D-1.2)/s);mi=[(45,[69,72,76]),(41,[65,69,72]),(43,[67,71,74]),(40,[64,68,71])];ma=[(48,[72,76,79]),(43,[67,71,74]),(45,[69,72,76]),(41,[65,69,72])]
for i in range(pas):
    t=i*s;joy=t>=X;ba,ac=(ma if joy else mi)[i//16%4];q=i%16
    if q in((0,3,6,8,11,14) if joy else(0,6,10)):put(kal(ac[(i*5+i//16)%3]+(12 if joy and q in(6,14) else 0)),t+r.normal(0,.004),.2,.3+.4*(i%2))
    if q in((0,6,8,14) if joy else(0,8)):put(bas(ba-12 if ba>44 else ba),t,.42)
    if joy:
        if q in(0,3,8,10):put(tam(105,16,.1),t,.34)
        if q in(4,7,12,14,15):put(tam(260,26,.35),t,.16,.62)
        if q%2==0:put(sh(),t,.05,.35)
    elif q in(0,2):put(tam(62,14,.03),t,.3)
o=np.stack([L[:n],R[:n]],1);d=int(.19*sr);o[d:]+=.18*o[:-d,::-1];t=np.arange(n)/sr;o*=np.minimum(1,(D-t)/1.5)[:,None];o*=.7/abs(o).max()
f=wave.open(sys.argv[1],'wb');f.setnchannels(2);f.setsampwidth(2);f.setframerate(sr);f.writeframes((o*32767).astype('<i2').tobytes())
