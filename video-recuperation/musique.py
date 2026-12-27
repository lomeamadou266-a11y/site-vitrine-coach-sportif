# Musique douce originale (nappes, notes pincées façon kora, bruit d'eau), 22,54 s
import numpy as np,wave,sys
sr=48000;D=22.54;n=int(sr*D);t=np.arange(n)/sr;r=np.random.default_rng(3);L=np.zeros(n+sr*6);R=L.copy()
hz=lambda m:440*2**((m-69)/12)
def put(x,t0,g,p):
    i=int(t0*sr);x=x[:len(L)-i];L[i:i+len(x)]+=x*g*np.cos(p*np.pi/2);R[i:i+len(x)]+=x*g*np.sin(p*np.pi/2)
def corde(m,d=3.2):
    f=hz(m);k=np.arange(int(sr*d))/sr;x=sum(np.sin(2*np.pi*f*h*(1+.0002*h*h)*k)*np.exp(-k*(1.1+.9*h))/h**1.35 for h in range(1,9))
    return x*np.minimum(1,k/.004)
def nappe(ms,d):
    k=np.arange(int(sr*d))/sr;e=np.sin(np.pi*np.clip(k/d,0,1))**.8;x=0
    for m in ms:
        for c in(-.05,.05):x=x+np.sin(2*np.pi*hz(m+c)*k+r.random()*6)+.25*np.sin(4*np.pi*hz(m+c)*k)
    return x*e
A=[(38,[50,57,62,66]),(35,[47,54,59,62]),(31,[43,55,59,62]),(33,[45,57,61,64]),(38,[50,57,62,66])];b=4.4
mel=[[74,69,66,69,78,74],[71,66,62,66,74,71],[74,71,67,71,79,78],[76,73,69,73,81,76],[74,69,66,62,74]]
for i,(ba,ac) in enumerate(A):
    t0=i*b;x=nappe(ac,b+2.4);put(x,max(0,t0-.6),.035,.35);put(nappe(ac,b+2.4),max(0,t0-.6),.035,.65);put(corde(ba+12,4),t0+.1,.16,.5)
    for j,m in enumerate(mel[i]):put(corde(m),t0+.25+j*b/6+r.normal(0,.012),.13*(1 if j%2==0 else .75),.3+.4*(j%3)/2)
# eau
N=len(L);F=np.fft.rfft(r.standard_normal(N));q=np.fft.rfftfreq(N,1/sr);F*=np.exp(-(q/900)**1.2)*(q>120);w=np.fft.irfft(F,N);w/=w.std();T=np.arange(N)/sr
L+=w*.012*(1+.7*np.sin(2*np.pi*T/5.5));R+=np.roll(w,900)*.012*(1+.7*np.sin(2*np.pi*T/5.5+.8))
# réverbération
k=np.arange(int(sr*2.4))/sr
def rev(x):
    h=r.standard_normal(len(k))*np.exp(-k*2.6);h[:900]=0;h/=np.sqrt((h**2).sum());M=1<<21;return np.fft.irfft(np.fft.rfft(x,M)*np.fft.rfft(h,M),M)[:n]
o=np.stack([L[:n]+.33*rev(L),R[:n]+.33*rev(R)],1);o*=np.minimum(1,np.minimum(t/.8,(D-t)/2.2).clip(0))[:,None];o*=.7/abs(o).max()
f=wave.open(sys.argv[1],'wb');f.setnchannels(2);f.setsampwidth(2);f.setframerate(sr);f.writeframes((o*32767).astype('<i2').tobytes())
